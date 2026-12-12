import { z } from "zod";

export interface DocumentRecord {
  id: string;
  ownerId: string;
  title: string;
  filename: string;
  contentType: string;
  sizeBytes: number;
  /** Where the bytes live in `FileStorage`; chosen before the row exists, so it is not the id. */
  storageKey: string;
  createdAt: Date;
}

export const MAX_UPLOAD_BYTES = 5 * 1024 * 1024;

/** Validated input of the upload action. TODO: fill in the rules (title length, size, allowed MIME types: `application/pdf`,
 * `text/markdown`, `text/plain`). */
export const uploadInputSchema = z.object({
  title: z.string(),
  file: z.instanceof(File),
});

export type UploadInput = z.infer<typeof uploadInputSchema>;

export type ActionResult<T> =
  | { ok: true; data: T }
  | { ok: false; error: string; fieldErrors?: Record<string, string[]> };

/**
 * Turns the raw `FormData` of the upload form into a validated `UploadInput`.
 * Invalid input is returned as `{ ok: false, fieldErrors }`, it does not throw.
 */
export function parseUploadForm(_form: FormData): ActionResult<UploadInput> {
  throw new Error("not implemented");
}
