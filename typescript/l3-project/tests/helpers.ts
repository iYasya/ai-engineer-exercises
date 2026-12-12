import { KnowledgeAssistantClient } from "../src/client.js";
import type { FakeReply } from "../src/testing/fake-backend.js";
import { fakeBackend } from "../src/testing/fake-backend.js";

/** Client wired to a fake backend, no real sleeping between retries. */
export function makeClient(replies: FakeReply[], overrides: { timeoutMs?: number } = {}) {
  const backend = fakeBackend(replies);
  const sleeps: number[] = [];
  const client = new KnowledgeAssistantClient({
    baseUrl: "http://fake.test",
    fetch: backend.fetch,
    timeoutMs: overrides.timeoutMs ?? 1_000,
    retry: {
      maxAttempts: 3,
      baseDelayMs: 100,
      maxDelayMs: 1_000,
      sleep: (ms) => {
        sleeps.push(ms);
        return Promise.resolve();
      },
      random: () => 0.5,
    },
  });
  return { client, backend, sleeps };
}

export const validAnswer = {
  answer: "Refunds take 5 days.",
  citations: [{ source: "policy.md", snippet: "Refunds are processed...", score: 0.91 }],
};
