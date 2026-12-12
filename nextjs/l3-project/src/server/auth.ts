import "server-only";

export interface Session {
  userId: string;
  email: string;
}

export class UnauthorizedError extends Error {}
export class ForbiddenError extends Error {}

/** Where the current session comes from; the real one reads the cookie (Auth.js or similar). */
export type GetSession = () => Promise<Session | null>;

/**
 * The production session source wired in `container.ts`: reads the session cookie (`cookies()` from
 * `next/headers`) and verifies it with `AUTH_SECRET` — Auth.js `auth()` or your own signed cookie.
 * Returns `null` for a missing, expired or tampered cookie; never trusts a header set by `proxy.ts`.
 */
export const getSessionFromCookies: GetSession = async () => {
  throw new Error("not implemented");
};

/**
 * Returns the session or throws.
 * @throws UnauthorizedError when there is no session. Call it first in every Server Action and
 * Route Handler: the proxy (`proxy.ts`) is not a security boundary.
 */
export async function requireSession(_getSession: GetSession): Promise<Session> {
  throw new Error("not implemented");
}
