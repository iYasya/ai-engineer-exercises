/**
 * Needs a running PostgreSQL (set `DATABASE_URL`); run with `npm run test:integration`.
 * Not part of `npm test`. Start the database yourself, for example with docker compose.
 */
import { describe, it } from "vitest";

const TODO = "not written yet";

describe("PostgresChatStore", () => {
  it.skip("saves and loads a chat with its UIMessage parts intact", () => {
    throw new Error(TODO);
  });

  it.skip("does not let one user load or overwrite another user's chat", () => {
    throw new Error(TODO);
  });

  it.skip("stores usage and cost per assistant message", () => {
    throw new Error(TODO);
  });
});
