import type { ReactNode } from "react";

export default function RootLayout({ children }: { children: ReactNode }) {
  // TODO: navigation (list, upload) and the signed-in user.
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
