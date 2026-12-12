import type { GetSession } from "./auth";
import type { ActionResult, DocumentRecord } from "./documents";
import type { DocumentRepository } from "./repository";
import type { FileStorage } from "./storage";

/** Everything the use cases need, injected so tests can pass fakes. */
export interface Deps {
  getSession: GetSession;
  repo: DocumentRepository;
  storage: FileStorage;
  /** `revalidatePath` in production, a spy in tests. */
  revalidate: (path: string) => void;
}

/**
 * Lists the current user's documents, newest first.
 * @throws UnauthorizedError without a session.
 */
export function listDocuments(_deps: Deps): Promise<DocumentRecord[]> {
  throw new Error("not implemented");
}

/**
 * The current user's document, or `null` when it does not exist or is not theirs
 * (the same answer in both cases, so ids of other users cannot be probed).
 * @throws UnauthorizedError without a session.
 */
export function getDocument(_deps: Deps, _id: string): Promise<DocumentRecord | null> {
  throw new Error("not implemented");
}

/**
 * Body of the upload Server Action: session check first, then `parseUploadForm`, then storage and
 * metadata, then `revalidate("/documents")`. Validation errors come back as `{ ok: false }`.
 * If saving metadata fails after the bytes were stored, the bytes must not be left behind.
 * @throws UnauthorizedError without a session.
 */
export function uploadDocument(_deps: Deps, _form: FormData): Promise<ActionResult<DocumentRecord>> {
  throw new Error("not implemented");
}

/**
 * Deletes the current user's document and its bytes, then revalidates the list.
 * @returns `{ ok: false }` when the document is not found or not theirs.
 * @throws UnauthorizedError without a session.
 */
export function deleteDocument(_deps: Deps, _id: string): Promise<ActionResult<{ id: string }>> {
  throw new Error("not implemented");
}

/**
 * Bytes plus metadata for the download Route Handler; same ownership rule as `getDocument`.
 * @throws UnauthorizedError without a session.
 */
export function readDocumentFile(
  _deps: Deps,
  _id: string,
): Promise<{ record: DocumentRecord; bytes: Uint8Array } | null> {
  throw new Error("not implemented");
}
