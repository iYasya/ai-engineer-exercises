import type { ServiceClaims, Session } from "./models.js";

export interface ServiceTokenConfig {
  /** HS256 shared secret. In production it comes from the environment, never from source. */
  secret: Uint8Array;
  issuer: string;
  /** The backend's name; the backend rejects tokens minted for another audience. */
  audience: string;
  /** Token lifetime; keep it to seconds or a few minutes. */
  ttlSeconds: number;
}

export type AuthErrorCode =
  | "missing_token"
  | "invalid_signature"
  | "expired"
  | "wrong_audience"
  | "wrong_issuer"
  | "missing_claim"
  | "tenant_mismatch";

export class AuthError extends Error {
  constructor(
    readonly code: AuthErrorCode,
    message?: string,
  ) {
    super(message ?? code);
    this.name = "AuthError";
  }
}

/**
 * Mints the token the BFF sends to the backend (use `jose`'s `SignJWT`).
 *
 * - Claims: `sub` = `session.userId`, `tenant` = `session.tenantId`, `aud`, `iss`, `iat`, `exp = iat + ttlSeconds`.
 * - `nowSeconds` (default: current time) makes tests deterministic.
 */
export function signServiceToken(
  _session: Session,
  _config: ServiceTokenConfig,
  _nowSeconds?: number,
): Promise<string> {
  throw new Error("not implemented");
}

/**
 * The backend-side check (written here in TypeScript so it is testable; the FastAPI side repeats it).
 *
 * @throws AuthError `missing_token` for an empty token, `invalid_signature`, `expired`,
 * `wrong_audience`, `wrong_issuer`, or `missing_claim` (no `sub` or `tenant`).
 * @returns the claims of a valid token.
 */
export function verifyServiceToken(
  _token: string | null | undefined,
  _config: ServiceTokenConfig,
  _nowSeconds?: number,
): Promise<ServiceClaims> {
  throw new Error("not implemented");
}

/** Tenant isolation: succeeds only when the claims' tenant owns the resource, else throws `AuthError("tenant_mismatch")`. */
export function assertSameTenant(_claims: ServiceClaims, _resourceTenantId: string): void {
  throw new Error("not implemented");
}
