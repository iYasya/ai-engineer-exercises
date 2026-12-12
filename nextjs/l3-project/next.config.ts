import type { NextConfig } from "next";

const config: NextConfig = {
  // TODO: `experimental.serverActions.bodySizeLimit: "6mb"` (5 MB plus multipart overhead). Server Actions
  // accept 1 MB bodies by default, so a 5 MB upload fails without it.
  // TODO: `output: "standalone"` for the Docker image (see Dockerfile).
};

export default config;
