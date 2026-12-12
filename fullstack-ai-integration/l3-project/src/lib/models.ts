import type { components } from "../generated/schema.js";

/** Wire types come from the OpenAPI schema (`npm run gen:types`); never retype them by hand. */
export type ChatRequest = components["schemas"]["ChatRequest"];
export type UploadRequest = components["schemas"]["UploadRequest"];
export type UploadTicket = components["schemas"]["UploadTicket"];
export type IndexingProgress = components["schemas"]["IndexingProgress"];

/** The signed-in user as the Next.js session knows it. */
export interface Session {
  userId: string;
  tenantId: string;
}

/** Claims of the short-lived token the BFF sends to the backend. */
export interface ServiceClaims {
  /** The user id. */
  sub: string;
  tenant: string;
  aud: string;
  iat: number;
  exp: number;
}

/** W3C Trace Context fields (`traceparent`). */
export interface TraceContext {
  /** 32 lowercase hex characters, not all zeros. */
  traceId: string;
  /** 16 lowercase hex characters, not all zeros. */
  spanId: string;
  sampled: boolean;
}

/** One parsed server-sent event. */
export interface SseEvent {
  /** `message` when the frame has no `event:` line. */
  event: string;
  /** Multiple `data:` lines joined with `\n`. */
  data: string;
}
