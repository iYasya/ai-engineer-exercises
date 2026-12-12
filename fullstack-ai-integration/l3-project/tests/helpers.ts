import type { ServiceTokenConfig } from "../src/lib/auth.js";
import { FakeBackend, type FakeBackendOptions } from "../src/lib/fake-backend.js";
import type { HandlerDeps } from "../src/lib/handlers.js";
import { InMemoryIdempotencyStore } from "../src/lib/idempotency.js";
import type { Session } from "../src/lib/models.js";

export const ALICE: Session = { userId: "alice", tenantId: "acme" };
export const BOB: Session = { userId: "bob", tenantId: "globex" };

export const tokenConfig: ServiceTokenConfig = {
  secret: new TextEncoder().encode("test-secret-test-secret-test-secret"),
  issuer: "web",
  audience: "knowledge-api",
  ttlSeconds: 60,
};

/** Handler dependencies with a `FakeBackend`; `session` is what `getSession` returns for every request. */
export function makeDeps(
  session: Session | null = ALICE,
  options: FakeBackendOptions = {},
): HandlerDeps & { backend: FakeBackend } {
  return {
    backend: new FakeBackend(options),
    tokenConfig,
    idempotency: new InMemoryIdempotencyStore(60_000),
    getSession: () => Promise.resolve(session),
  };
}

export function jsonRequest(url: string, body: unknown, headers: Record<string, string> = {}): Request {
  return new Request(url, {
    method: "POST",
    headers: { "content-type": "application/json", ...headers },
    body: JSON.stringify(body),
  });
}
