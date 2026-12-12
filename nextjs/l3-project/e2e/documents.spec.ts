import { test } from "@playwright/test";

// Needs a built app and PostgreSQL; run with `npm run test:e2e` (CI only).

test.skip("sign in, upload a document, see it in the list, open it, sign out", async () => {
  // TODO: the key flow end to end.
});

test.skip("a second user cannot open the first user's document", async () => {});
