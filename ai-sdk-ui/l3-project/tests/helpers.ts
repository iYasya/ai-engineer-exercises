/**
 * Test infrastructure (already working): a scripted model and shared fixtures.
 * `scriptedModel` replaces the real LLM, so no test touches the network.
 */
import { simulateReadableStream } from "ai";
import { MockLanguageModelV4 } from "ai/test";
import type { LanguageModelV4Content, LanguageModelV4StreamPart } from "@ai-sdk/provider";
import type { Actor } from "../src/models";
import { FakeOpsData } from "../src/ops-data";
import { InMemoryChatStore } from "../src/chat-store";
import type { ProviderConfig } from "../src/providers";

export const TODO = "not written yet";

/** One scripted model turn: plain text, or a tool call with JSON input. */
export type Turn =
  | { text: string }
  | { toolCall: { name: string; input: unknown; id?: string } };

const USAGE = {
  inputTokens: { total: 10, noCache: 10, cacheRead: 0, cacheWrite: 0 },
  outputTokens: { total: 5, text: 5, reasoning: 0 },
};

/**
 * A model that answers the n-th model call (a `streamText` or `generateText` step, one shared
 * counter) with the n-th turn. Inspect `model.doStreamCalls` / `model.doGenerateCalls` to assert
 * what was sent (messages, tools, tool choice).
 */
export function scriptedModel(turns: Turn[]): MockLanguageModelV4 {
  let step = 0;
  const next = (): Turn => {
    const turn = turns[step++];
    if (!turn) throw new Error("scriptedModel: no more turns");
    return turn;
  };
  return new MockLanguageModelV4({
    doGenerate: async () => {
      const turn = next();
      const content: LanguageModelV4Content[] =
        "text" in turn
          ? [{ type: "text", text: turn.text }]
          : [
              {
                type: "tool-call",
                toolCallId: turn.toolCall.id ?? `call-${step}`,
                toolName: turn.toolCall.name,
                input: JSON.stringify(turn.toolCall.input),
              },
            ];
      const finishReason = "text" in turn ? ("stop" as const) : ("tool-calls" as const);
      return {
        content,
        finishReason: { unified: finishReason, raw: finishReason },
        usage: USAGE,
        warnings: [],
      };
    },
    doStream: async () => {
      const turn = next();
      const body: LanguageModelV4StreamPart[] =
        "text" in turn
          ? [
              { type: "text-start", id: "t1" },
              { type: "text-delta", id: "t1", delta: turn.text },
              { type: "text-end", id: "t1" },
            ]
          : [
              {
                type: "tool-call",
                toolCallId: turn.toolCall.id ?? `call-${step}`,
                toolName: turn.toolCall.name,
                input: JSON.stringify(turn.toolCall.input),
              },
            ];
      const finishReason = "text" in turn ? ("stop" as const) : ("tool-calls" as const);
      return {
        stream: simulateReadableStream({
          chunks: [
            { type: "stream-start", warnings: [] },
            ...body,
            { type: "finish", finishReason: { unified: finishReason, raw: finishReason }, usage: USAGE },
          ] satisfies LanguageModelV4StreamPart[],
        }),
      };
    },
  }) as MockLanguageModelV4;
}

export const operator: Actor = { userId: "u-operator", role: "operator" };
export const viewer: Actor = { userId: "u-viewer", role: "viewer" };

/** Explicit test prices, not real ones. */
export const testConfig: ProviderConfig = {
  provider: "anthropic",
  model: "test-model",
  price: { inputPerMTok: 1, outputPerMTok: 2 },
};

export function makeFixtures() {
  return { data: new FakeOpsData(), store: new InMemoryChatStore() };
}
