// TODO: k6 script for the HPA test (run it with `k6 run load/k6.js` against a port-forward or an
// in-cluster Service). The deployment runs with LLM_PROVIDER=fake, so this costs nothing.
// TODO: read the base URL from __ENV.BASE_URL.
// TODO: POST {prompt} to /v1/chat/stream and check that the stream ends with a `done` event.
export const options = {
  vus: 50,
  duration: "5m",
  // TODO: thresholds: failed requests rate == 0.
};

export default function () {
  // TODO: one request per iteration.
}
