import type { Deps } from "@/server/service";
import { InMemoryDocumentRepository } from "@/server/repository";
import { InMemoryFileStorage } from "@/server/storage";
import type { Session } from "@/server/auth";

export const alice: Session = { userId: "alice", email: "alice@example.com" };
export const bob: Session = { userId: "bob", email: "bob@example.com" };

export function makeDeps(session: Session | null = alice) {
  const revalidated: string[] = [];
  const deps: Deps = {
    getSession: async () => session,
    repo: new InMemoryDocumentRepository(),
    storage: new InMemoryFileStorage(),
    revalidate: (path) => revalidated.push(path),
  };
  return { deps, revalidated };
}

export function uploadForm(title: string, name = "a.txt", body = "hello", type = "text/plain"): FormData {
  const form = new FormData();
  form.set("title", title);
  form.set("file", new File([body], name, { type }));
  return form;
}
