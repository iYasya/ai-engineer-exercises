import type { ToolSet } from "ai";
import type { Actor } from "./models";
import type { OpsData } from "./ops-data";

export interface ToolDeps {
  /** The authenticated user; tools must use this, never an id from the model's input. */
  actor: Actor;
  data: OpsData;
}

/**
 * Builds the assistant's tools for one request, closed over `deps`.
 *
 * Required: at least three tools with Zod `inputSchema`s whose results the UI renders as
 * components, for example `searchDocs`, `showOrders` (read-only) and `sendEmail` or
 * `cancelOrder` (change data).
 *
 * - Read tools check `assertCan` and return plain serializable data.
 * - Mutating tools must not run on the model's say-so alone: they need approval (see
 *   `src/approval.ts`) and still call `assertCan` inside `execute`.
 * - Errors (permission, unknown id) are returned or thrown so the model gets them as a tool
 *   result and the conversation continues.
 */
export function createTools(deps: ToolDeps): ToolSet {
  throw new Error("not implemented");
}

/** The names of the tools that change data. `approvalConfig` needs exactly this set. */
export const MUTATING_TOOLS: readonly string[] = [];
