import { z } from "zod";
import type { Result } from "./errors.js";
import type { components } from "./generated/schema.js";

/** Generated (compile-time) types are the source of truth for the wire format. */
export type AskRequest = components["schemas"]["AskRequest"];
export type AskResponseWire = components["schemas"]["AskResponse"];
export type StreamEventWire = components["schemas"]["StreamEvent"];

/**
 * TODO: Zod schemas that mirror the generated types (runtime validation).
 * Types disappear after compilation, so `fetch` bodies and SSE `data:` payloads are `unknown`
 * until they pass these schemas.
 */
export declare const citationSchema: z.ZodType<components["schemas"]["Citation"]>;
export declare const askResponseSchema: z.ZodType<AskResponseWire>;
export declare const streamEventSchema: z.ZodType<StreamEventWire>;

/**
 * Validates an unknown value (parsed JSON) against `schema`.
 * @returns `{ ok: true, value }`, or `{ ok: false, error }` with `kind: "validation"` and one
 * readable issue per Zod issue (path + message). Never throws on bad input.
 */
export function parseWith<T>(schema: z.ZodType<T>, data: unknown): Result<T> {
  void schema;
  void data;
  throw new Error("not implemented");
}
