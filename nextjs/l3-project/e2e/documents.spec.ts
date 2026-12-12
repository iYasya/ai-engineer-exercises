import { test } from "@playwright/test";

// Needs a built app and PostgreSQL; run with `npm run test:e2e` (CI only).

test.skip("sign in, upload, see it in the list, open it, delete it", async () => {
  // TODO: the key flow end to end: sign in -> upload -> see it in the list -> open -> delete.
});

test.skip("a second user cannot open the first user's document", async () => {});
