/**
 * Test infrastructure (already working): a deterministic fake `fetch` standing in for the backend.
 * Nothing here touches the network.
 */
import type { StreamEventWire } from "../schemas.js";

export type FakeReply =
  | { type: "json"; status: number; body: unknown; headers?: Record<string, string> }
  | { type: "sse"; chunks: string[]; chunkDelayMs?: number }
  | { type: "network-error"; message: string }
  | { type: "hang" };

export interface FakeRequest {
  method: string;
  url: string;
  body: unknown;
  signal: AbortSignal | undefined;
  bodyCancelled: boolean;
}

export interface FakeBackend {
  fetch: typeof fetch;
  /**
   * Requests received so far: method, url, parsed JSON body, the request's `signal` (to assert it
   * was aborted) and, for `sse` replies, whether the consumer cancelled the response body.
   */
  requests: FakeRequest[];
}

/**
 * Replies are consumed in order; the last one repeats. Like real `fetch`, an already-aborted signal
 * rejects at once with its reason. `hang` waits until the request signal aborts; an `sse` body errors
 * with the signal's reason when the signal aborts mid-stream.
 */
export function fakeBackend(replies: FakeReply[]): FakeBackend {
  const requests: FakeBackend["requests"] = [];
  let index = 0;

  const fakeFetch = (async (input: RequestInfo | URL, init?: RequestInit): Promise<Response> => {
    const reply = replies[Math.min(index, replies.length - 1)];
    index += 1;
    const rawBody = typeof init?.body === "string" ? init.body : undefined;
    const signal = init?.signal ?? undefined;
    const record: FakeRequest = {
      method: init?.method ?? "GET",
      url: String(input),
      body: rawBody === undefined ? undefined : (JSON.parse(rawBody) as unknown),
      signal,
      bodyCancelled: false,
    };
    requests.push(record);
    if (reply === undefined) throw new Error("fakeBackend needs at least one reply");
    if (signal?.aborted) throw signal.reason;

    switch (reply.type) {
      case "json":
        return new Response(JSON.stringify(reply.body), {
          status: reply.status,
          headers: { "content-type": "application/json", ...reply.headers },
        });
      case "network-error":
        throw new TypeError(reply.message);
      case "hang":
        return new Promise<Response>((_resolve, reject) => {
          signal?.addEventListener("abort", () => reject(signal.reason), { once: true });
        });
      case "sse": {
        const encoder = new TextEncoder();
        const body = new ReadableStream<Uint8Array>({
          async start(controller) {
            signal?.addEventListener("abort", () => controller.error(signal.reason), { once: true });
            for (const chunk of reply.chunks) {
              if (reply.chunkDelayMs) await new Promise((r) => setTimeout(r, reply.chunkDelayMs));
              if (record.bodyCancelled) return;
              if (signal?.aborted) return controller.error(signal.reason);
              controller.enqueue(encoder.encode(chunk));
            }
            controller.close();
          },
          cancel() {
            record.bodyCancelled = true;
          },
        });
        return new Response(body, { status: 200, headers: { "content-type": "text/event-stream" } });
      }
    }
  }) as typeof fetch;

  return { fetch: fakeFetch, requests };
}

/** Encodes events as SSE text (`data: <json>\n\n` each) for use as `sse` chunks. */
export function sseEvents(events: StreamEventWire[]): string {
  return events.map((e) => `data: ${JSON.stringify(e)}\n\n`).join("");
}

/** Splits `text` into pieces of at most `size` characters, to simulate events cut between chunks. */
export function splitEvery(text: string, size: number): string[] {
  const out: string[] = [];
  for (let i = 0; i < text.length; i += size) out.push(text.slice(i, i + size));
  return out;
}
