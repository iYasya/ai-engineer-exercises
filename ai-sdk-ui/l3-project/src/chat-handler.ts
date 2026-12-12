import type { LanguageModel, UIMessage } from "ai";
import type { Actor } from "./models";
import type { ChatStore } from "./chat-store";
import type { OpsData } from "./ops-data";
import type { ProviderConfig } from "./providers";

/** Everything the handler needs, injected so tests can pass a mock model and fakes. */
export interface ChatDeps {
  model: LanguageModel;
  providerConfig: ProviderConfig;
  store: ChatStore;
  data: OpsData;
  /** Resolves the authenticated user from the request (cookie, header), or `null`. */
  authenticate(req: Request): Promise<Actor | null>;
  approvalSecret: string;
}

/** The JSON body the client sends: the chat id and the messages (the last one is new). */
export interface ChatRequestBody {
  id: string;
  messages: UIMessage[];
  /** Set by the client when regenerating the last answer. */
  trigger?: "submit-message" | "regenerate-message";
}

/**
 * The logic of `POST /api/chat`, kept out of `app/` so tests call it without Next.js.
 *
 * - 401 without an actor; 400 for an invalid body or invalid `UIMessage`s (validate the
 *   messages, do not trust them); 404/403 for a chat that belongs to someone else.
 * - Streams the answer with `streamText`, the tools from `createTools`, `toolApproval` and the
 *   approval secret, and a tool loop capped at 5 steps.
 * - Regenerate drops the last assistant message and answers again.
 * - When the answer finishes, saves the full messages and the usage and cost of the new
 *   assistant message; an aborted stream saves what arrived and records no usage it lacks.
 * - Returns the UI message stream `Response`. Errors reach the client as a stream error part,
 *   not as a leaked stack trace.
 */
export async function handleChat(req: Request, deps: ChatDeps): Promise<Response> {
  throw new Error("not implemented");
}

/** `GET /api/chat/[id]` logic: the stored messages of the caller's own chat, or 404. */
export async function handleLoadChat(
  chatId: string,
  req: Request,
  deps: ChatDeps,
): Promise<Response> {
  throw new Error("not implemented");
}
