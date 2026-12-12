/** Test plan (project point 2, rendering): `toolPartView` is pure, so no DOM is needed. */
import { describe, it } from "vitest";
import { TODO } from "./helpers";

describe("tool part view model", () => {
  it.skip("input-streaming maps to a skeleton", () => {
    throw new Error(TODO);
  });

  it.skip("input-available maps to running", () => {
    throw new Error(TODO);
  });

  it.skip("approval-requested carries the approval id and the input", () => {
    throw new Error(TODO);
  });

  it.skip("output-available carries the output for the component", () => {
    throw new Error(TODO);
  });

  it.skip("output-error maps to an error with a message", () => {
    throw new Error(TODO);
  });

  it.skip("output-denied maps to denied", () => {
    throw new Error(TODO);
  });

  it.skip("dynamic-tool parts are handled like static ones", () => {
    throw new Error(TODO);
  });

  it.skip("text parts return null", () => {
    throw new Error(TODO);
  });

  it.skip("hasPendingApproval is true only while the last assistant message waits", () => {
    throw new Error(TODO);
  });
});
