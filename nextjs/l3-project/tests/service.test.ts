import { describe, it } from "vitest";

describe("listDocuments", () => {
  it.skip("returns only the current user's documents, newest first", () => {});
  it.skip("throws UnauthorizedError without a session", () => {});
});

describe("getDocument", () => {
  it.skip("returns null for another user's document, same as for an unknown id", () => {});
});

describe("uploadDocument", () => {
  it.skip("checks the session before reading the form", () => {});
  it.skip("rejects an empty title, an oversized file and a disallowed type with field errors", () => {});
  it.skip("stores bytes and metadata for the current user and revalidates /documents", () => {});
  it.skip("removes the stored bytes when saving metadata fails", () => {});
});

describe("deleteDocument", () => {
  it.skip("deletes own document and its bytes, then revalidates", () => {});
  it.skip("cannot delete another user's document", () => {});
  it.skip("throws UnauthorizedError without a session", () => {});
});

describe("readDocumentFile", () => {
  it.skip("returns bytes for the owner and null for anyone else", () => {});
});
