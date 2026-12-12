import { describe, it } from "vitest";

// Needs a running backend (e.g. the Enterprise Knowledge Assistant). Excluded unless LIVE=1.
describe("live backend", () => {
  it.skip("ask returns a validated answer from BACKEND_URL", () => {});
  it.skip("streamAnswer streams events from BACKEND_URL and can be aborted", () => {});
});
