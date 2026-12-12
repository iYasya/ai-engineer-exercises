import { describe, it } from "vitest";

// Needs DATABASE_URL; run with `npm run test:integration`.
describe("PostgresDocumentRepository", () => {
  it.skip("passes the same contract as InMemoryDocumentRepository", () => {});
  it.skip("never returns or deletes another owner's row", () => {});
});
