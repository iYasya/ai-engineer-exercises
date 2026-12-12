/**
 * Streams the document bytes with its content type. 401 without a session, 404 for an unknown or
 * foreign id. The session is checked here, not only in the proxy.
 */
export async function GET(
  _request: Request,
  _ctx: { params: Promise<{ id: string }> },
): Promise<Response> {
  throw new Error("not implemented");
}
