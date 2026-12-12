# TODO: multi-stage build around `output: "standalone"`.
# deps stage:   npm ci
# build stage:  npm run build   (no secrets as build args or ENV)
# runtime:      copy .next/standalone, .next/static and public; run as a non-root user;
#               DATABASE_URL and AUTH_SECRET come from `docker run -e`, never from the image.
FROM node:24-slim
CMD ["node", "server.js"]
