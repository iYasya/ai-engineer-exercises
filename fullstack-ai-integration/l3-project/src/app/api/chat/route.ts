// Next.js 16 Route Handler. Wire it to `handleChat` from src/lib/handlers.ts with real dependencies
// (session lookup, HttpBackendClient, secrets from the environment). Keep it a thin adapter.
export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(_request: Request): Promise<Response> {
  throw new Error("not implemented");
}
