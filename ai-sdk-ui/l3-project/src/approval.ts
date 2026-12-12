import type { ToolApprovalConfiguration, ToolSet } from "ai";

/**
 * The `toolApproval` option for `streamText`: every tool in `MUTATING_TOOLS` returns
 * `"user-approval"`, read-only tools return `"not-applicable"`. Where a policy says so (for
 * example an amount over a limit), decide per call from the tool input.
 */
export function approvalConfig(tools: ToolSet): ToolApprovalConfiguration<ToolSet, unknown> {
  throw new Error("not implemented");
}

/**
 * The secret passed as `experimental_toolApprovalSecret`, so approvals are signed by the server
 * and a forged approval from the browser is rejected. Reads the environment; throws if it is
 * missing instead of falling back to an empty or default secret.
 */
export function approvalSecret(env: Record<string, string | undefined>): string {
  throw new Error("not implemented");
}
