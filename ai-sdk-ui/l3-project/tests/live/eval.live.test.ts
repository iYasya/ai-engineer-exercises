/**
 * Calls the real model configured in the environment (needs an API key and costs money); run with
 * `npm run test:live`. Not part of `npm test`.
 */
import { describe, it } from "vitest";

const TODO = "not written yet";

describe("tool-selection eval against the real model", () => {
  it.skip("picks the expected tool on at least 90% of EVAL_CASES (threshold 0.9)", () => {
    throw new Error(TODO);
  });
});
