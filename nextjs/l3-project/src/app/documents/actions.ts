"use server";

import type { ActionResult } from "@/server/documents";

/** Thin wrapper: `getDeps()` + `uploadDocument`. Redirects or returns `ActionResult` for `useActionState`. */
export async function uploadAction(
  _prev: ActionResult<unknown> | null,
  _form: FormData,
): Promise<ActionResult<unknown>> {
  throw new Error("not implemented");
}

/** Thin wrapper: `getDeps()` + `deleteDocument`. */
export async function deleteAction(_id: string): Promise<ActionResult<{ id: string }>> {
  throw new Error("not implemented");
}
