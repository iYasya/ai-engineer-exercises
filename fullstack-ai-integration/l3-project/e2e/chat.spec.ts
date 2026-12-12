import { test } from "@playwright/test";

// Runs against the Next.js app with the backend replaced by a fake server that streams a fixed response.
test.describe("chat", () => {
  test.skip("shows the streamed answer token by token", async () => {});
  test.skip("Stop cancels the stream and the UI can send again", async () => {});
  test.skip("upload shows progress until indexing is done", async () => {});
});
