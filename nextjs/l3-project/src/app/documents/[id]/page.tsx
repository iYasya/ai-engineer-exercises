/** In Next.js 16 `params` is a Promise. Unknown or foreign id: `notFound()`. */
export default async function DocumentPage(_props: {
  params: Promise<{ id: string }>;
}): Promise<never> {
  throw new Error("not implemented");
}
