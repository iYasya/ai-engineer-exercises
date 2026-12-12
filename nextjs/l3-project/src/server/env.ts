import "server-only";
import { z } from "zod";

/** Server-side configuration. Nothing here may be named `NEXT_PUBLIC_*`. */
export const serverEnvSchema = z.object({
  DATABASE_URL: z.string().min(1),
  AUTH_SECRET: z.string().min(1),
});

export type ServerEnv = z.infer<typeof serverEnvSchema>;

/**
 * Parses the given variables (default `process.env`) with `serverEnvSchema`.
 * @throws when a variable is missing, with a message that names it but never prints its value.
 */
export function loadServerEnv(_source: Record<string, string | undefined> = process.env): ServerEnv {
  throw new Error("not implemented");
}
