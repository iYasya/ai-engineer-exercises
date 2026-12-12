/**
 * Pure view logic for tool parts, kept free of React so it is testable with plain vitest.
 * Your components (`ToolPart`, `OrdersTable`, `ApprovalCard`, skeletons) switch on the result.
 */
import type { UIMessage } from "ai";

export type ToolPartView =
  | { kind: "skeleton"; toolName: string }
  | { kind: "running"; toolName: string }
  | { kind: "approval"; toolName: string; approvalId: string; input: unknown }
  | { kind: "result"; toolName: string; output: unknown }
  | { kind: "denied"; toolName: string; reason?: string }
  | { kind: "error"; toolName: string; message: string };

type Part = UIMessage["parts"][number];

/**
 * Maps one message part to what the UI shows, or `null` for parts that are not tool calls.
 * Covers every tool state of AI SDK v7: `input-streaming` (skeleton), `input-available`
 * (running), `approval-requested`, `approval-responded`, `output-available`, `output-error`
 * and `output-denied`, for static (`tool-<name>`) and `dynamic-tool` parts.
 */
export function toolPartView(part: Part): ToolPartView | null {
  throw new Error("not implemented");
}

/**
 * True when the last assistant message has a tool part waiting for the user's approval, so the
 * composer should be locked until they answer.
 */
export function hasPendingApproval(messages: UIMessage[]): boolean {
  throw new Error("not implemented");
}
