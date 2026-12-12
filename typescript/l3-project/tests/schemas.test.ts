import { describe, it } from "vitest";

describe("Zod schemas", () => {
  it.skip("a valid AskResponse parses and its type matches the generated type", () => {});
  it.skip("a response missing 'answer' is rejected with a validation error naming the path", () => {});
  it.skip("a citation with a non-numeric score is rejected", () => {});
  it.skip("an unknown stream event type is rejected", () => {});
  it.skip("each of the four stream events (text-delta, citation, error, finish) parses", () => {});
  it.skip("parseWith never throws on null, a string or an array", () => {});
});
