/** Test plan (project points 1 and 4): replace each `it.skip` with a real test. Call `handleChat` with a `scriptedModel` and the fakes from `helpers.ts`. */
import { describe, it } from "vitest";
import { TODO } from "./helpers";

describe("chat route: streaming, history, stop, regenerate", () => {
  it.skip("returns 401 without an authenticated user", () => {
    throw new Error(TODO);
  });

  it.skip("returns 400 for a malformed body or invalid UIMessages", () => {
    throw new Error(TODO);
  });

  it.skip("streams the model answer as a UI message stream response", () => {
    throw new Error(TODO);
  });

  it.skip("saves the full messages when the answer finishes", () => {
    throw new Error(TODO);
  });

  it.skip("restores a chat by id for its owner", () => {
    throw new Error(TODO);
  });

  it.skip("returns 404 for another user's chat id", () => {
    throw new Error(TODO);
  });

  it.skip("regenerate drops the last assistant message and answers again", () => {
    throw new Error(TODO);
  });

  it.skip("an aborted request keeps the partial answer and records no invented usage", () => {
    throw new Error(TODO);
  });

  it.skip("a model error reaches the client as a stream error without a stack trace", () => {
    throw new Error(TODO);
  });

  it.skip("the tool loop stops after 5 steps", () => {
    throw new Error(TODO);
  });
});
