import { describe, it } from "vitest";

// Hint: mock `@/server/container` (`vi.mock`) to return `makeDeps(...)` from ./helpers.
describe("GET /api/documents/[id]/file", () => {
  it.skip("returns 401 without a session", () => {});
  it.skip("returns 404 for another user's document", () => {});
  it.skip("returns the bytes with the stored content type for the owner", () => {});
});

describe("secrets stay on the server", () => {
  it.skip("modules that touch secrets import server-only", () => {});
  it.skip("no client component imports from @/server", () => {});
});
