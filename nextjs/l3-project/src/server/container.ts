import "server-only";
import type { Deps } from "./service";

/**
 * Builds the production `Deps`: `loadServerEnv`, a `pg` Pool, `PostgresDocumentRepository`,
 * `LocalDiskFileStorage` (its directory from your config), `getSessionFromCookies` and
 * `revalidatePath` from `next/cache`. Created once per process.
 */
export function getDeps(): Deps {
  throw new Error("not implemented");
}
