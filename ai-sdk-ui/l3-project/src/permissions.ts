import type { Actor } from "./models";

/** Names of the actions that change data or need a role. Extend as your tools need. */
export type Action = "orders.read" | "docs.read" | "email.send" | "orders.cancel";

/**
 * Whether `actor` may perform `action`. Decided in code from `actor.role`, never from the prompt
 * or from anything the model sent. Unknown actions are denied.
 */
export function can(actor: Actor, action: Action): boolean {
  throw new Error("not implemented");
}

/**
 * Throws `PermissionError` when `can(actor, action)` is false. Call it inside every mutating
 * tool's `execute`, even if the approval step already ran: approval is user data, not authority.
 */
export function assertCan(actor: Actor, action: Action): void {
  throw new Error("not implemented");
}

export class PermissionError extends Error {
  constructor(
    readonly action: Action,
    readonly userId: string,
  ) {
    super(`user ${userId} may not ${action}`);
    this.name = "PermissionError";
  }
}
