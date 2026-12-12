# AI Engineer Exercises

Practical work for the skill tree in [ai-engineer-learning-tracker](https://github.com/iYasya/ai-engineer-learning-tracker).
Exercises are grouped by skill, not by week: each top-level folder is a skill slug from the tracker's `skills/*.md`.

## Layout

```
<skill-slug>/
  l2-tasks/     # level 2: the skill's Tasks, one subfolder per task when it needs code
  l3-project/   # level 3: the skill's Project
```

Each code folder is a separate [uv](https://docs.astral.sh/uv/) project with its own dependencies. The fullstack-ai
folders (`typescript`, `nextjs`, `ai-sdk-ui`, `fullstack-ai-integration`) are npm projects instead.
Each level 3 project is a scaffold: stubs raise `NotImplementedError` and tests are skipped until you implement them.
A skill or level gets a folder only when there is work in it.

| Skill | Level | Folder | Topic |
| --- | --- | --- | --- |
| `python` | 3 | [`python/l3-project`](python/l3-project) | Log analyzer CLI: generators, formatter Protocol, entry point |
| `async-python` | 3 | [`async-python/l3-project`](async-python/l3-project) | Async HTTP client: concurrency limit, timeout, retry, stats |
| `testing` | 3 | [`testing/l3-project`](testing/l3-project) | Test suite for the backend-api project: mocks, PostgreSQL in a container, coverage |
| `backend-api` | 3 | [`backend-api/l3-project`](backend-api/l3-project) | Document Management API: FastAPI, auth, PostgreSQL, background processing |
| `api-design` | 3 | [`api-design/l3-project`](api-design/l3-project) | AI Document Service: REST v1, gRPC inference and GraphQL BFF contracts |
| `sql-postgres` | 3 | [`sql-postgres/l3-project`](sql-postgres/l3-project) | Async repository, Alembic migrations and indexed JSONB search on PostgreSQL |
| `docker-ci` | 3 | [`docker-ci/l3-project`](docker-ci/l3-project) | Dockerized AI app: Compose stack, worker queue, CI, tracing, LLM outage handling |
| `messaging-event-driven` | 3 | [`messaging-event-driven/l3-project`](messaging-event-driven/l3-project) | Event-driven ingestion: outbox, SNS to SQS, idempotent consumers, DLQ, LocalStack |
| `ml-basics` | 3 | [`ml-basics/l3-project`](ml-basics/l3-project) | Review text classifier: tuned scikit-learn pipeline, baseline comparison, error analysis |
| `llm-basics` | 3 | [`llm-basics/l3-project`](llm-basics/l3-project) | NumPy mini transformer matching GPT-2 logits, plus tokenizer cost report |
| `ai-system-design` | 3 | [`ai-system-design/l3-project`](ai-system-design/l3-project) | Multi-tenant knowledge assistant skeleton: quotas, routing, ingestion queue, tracing |
| `algorithms` | 3 | [`algorithms/l3-project`](algorithms/l3-project) | Live-coding prep: problems by pattern, AI-flavoured problems, benchmark |
| `llm-apis` | 3 | [`llm-apis/l3-project`](llm-apis/l3-project) | Chat with history on two providers: PostgreSQL history, token usage, truncation |
| `prompt-engineering` | 3 | [`prompt-engineering/l3-project`](prompt-engineering/l3-project) | Ticket triage with versioned prompts, eval set and injection tests |
| `structured-output` | 3 | [`structured-output/l3-project`](structured-output/l3-project) | AI Document Extractor: Structured Outputs, uncertainty, streaming, cost |
| `tool-calling` | 3 | [`tool-calling/l3-project`](tool-calling/l3-project) | CRM Assistant: validated, permission-checked, idempotent tool calls |
| `llm-reliability` | 3 | [`llm-reliability/l3-project`](llm-reliability/l3-project) | LLM gateway: two providers, retries, fallback, streaming, tracing |
| `llm-cost-latency` | 3 | [`llm-cost-latency/l3-project`](llm-cost-latency/l3-project) | Cost and latency of an LLM feature: recording, routing, caching, budgets |
| `text-to-sql` | 3 | [`text-to-sql/l3-project`](text-to-sql/l3-project) | Guarded read-only text-to-SQL chat with schema linking and execution-accuracy eval |
| `embeddings` | 3 | [`embeddings/l3-project`](embeddings/l3-project) | Semantic and keyword search over a cached embedding index, with comparison report |
| `vector-search` | 3 | [`vector-search/l3-project`](vector-search/l3-project) | Tenant-aware vector search service on PostgreSQL and pgvector with benchmark |
| `chunking-ingestion` | 3 | [`chunking-ingestion/l3-project`](chunking-ingestion/l3-project) | Incremental, idempotent Markdown/HTML/PDF ingestion into pgvector with chunking comparison |
| `retrieval-quality` | 3 | [`retrieval-quality/l3-project`](retrieval-quality/l3-project) | Advanced RAG retrieval: hybrid, rerank, rewriting, tenant filters, eval, CI gate |
| `rag-pipelines` | 3 | [`rag-pipelines/l3-project`](rag-pipelines/l3-project) | Basic RAG FastAPI service: pgvector, citations, ACL, refusal, eval, traces |
| `graph-rag` | 3 | [`graph-rag/l3-project`](graph-rag/l3-project) | GraphRAG: incremental updates, vector/graph/hybrid retrieval, judged eval |
| `search-relevance` | 3 | [`search-relevance/l3-project`](search-relevance/l3-project) | Product search on OpenSearch: analyzers, hybrid BM25 + k-NN, nDCG@10, alias rollout |
| `agent-architecture` | 3 | [`agent-architecture/l3-project`](agent-architecture/l3-project) | Customer support agent: durable state graph, budgets, human approval, eval |
| `agent-memory` | 3 | [`agent-memory/l3-project`](agent-memory/l3-project) | Travel assistant: thread history, context budgeting, long-term pgvector memory |
| `mcp` | 3 | [`mcp/l3-project`](mcp/l3-project) | CRM MCP server: typed tools, OAuth over Streamable HTTP, audit log, own client |
| `multi-agent` | 3 | [`multi-agent/l3-project`](multi-agent/l3-project) | Research supervisor with researcher, analyst, writer: durable, budgeted, traced, approval-gated |
| `coding-agents` | 3 | [`coding-agents/l3-project`](coding-agents/l3-project) | Issue-to-PR agent on Claude Agent SDK: sandbox, hooks, hidden-test eval |
| `eval-design` | 3 | [`eval-design/l3-project`](eval-design/l3-project) | Eval suite for a ticket classifier: error analysis, golden set, CIs, paired comparison |
| `llm-as-judge` | 3 | [`llm-as-judge/l3-project`](llm-as-judge/l3-project) | Calibrated judge: labels, structured verdicts, TPR/TNR with CIs, bias report |
| `eval-pipelines` | 3 | [`eval-pipelines/l3-project`](eval-pipelines/l3-project) | RAG eval pipeline: dataset, metrics, CI gate, run comparison, error analysis |
| `online-eval` | 3 | [`online-eval/l3-project`](online-eval/l3-project) | Online eval loop: logging, feedback, review sampling, judge, A/B tests, golden export |
| `prompt-injection` | 3 | [`prompt-injection/l3-project`](prompt-injection/l3-project) | Hardened email and document assistant with an injection bench, ASR report and confirmation gate |
| `guardrails` | 3 | [`guardrails/l3-project`](guardrails/l3-project) | Guardrail middleware: per-route rails, decision log, evaluation, fail modes, p95 latency |
| `llm-data-privacy` | 3 | [`llm-data-privacy/l3-project`](llm-data-privacy/l3-project) | PII-safe gateway: Presidio pseudonymisation, retention job, erasure endpoint |
| `red-teaming` | 3 | [`red-teaming/l3-project`](red-teaming/l3-project) | Security audit of a support agent: attacks, ASR, defences, CI regression gate |
| `llm-observability` | 3 | [`llm-observability/l3-project`](llm-observability/l3-project) | OpenTelemetry GenAI traces, metrics, masking, tail sampling and alerts |
| `llm-gateway` | 3 | [`llm-gateway/l3-project`](llm-gateway/l3-project) | Multi-team LLM gateway: virtual keys, distributed limits, routing, audit |
| `llm-release-management` | 3 | [`llm-release-management/l3-project`](llm-release-management/l3-project) | Release bundles, shadow traffic, sticky canary, automated analysis and rollback |
| `kubernetes` | 3 | [`kubernetes/l3-project`](kubernetes/l3-project) | LLM service on Kubernetes: Helm, HPA, safe rollouts, GPU pool |
| `gpu-fundamentals` | 3 | [`gpu-fundamentals/l3-project`](gpu-fundamentals/l3-project) | "Will the model fit on the GPU" CLI calculator: weights, KV cache, tensor parallelism, decode bound |
| `model-serving` | 3 | [`model-serving/l3-project`](model-serving/l3-project) | Self-hosted vLLM endpoint: compose, key-protected proxy, dashboard, load test |
| `quantization` | 3 | [`quantization/l3-project`](quantization/l3-project) | Reproducible quantization study: bf16 vs int8/FP8 vs int4, performance, quality, recommendation |
| `inference-optimization` | 3 | [`inference-optimization/l3-project`](inference-optimization/l3-project) | Inference benchmark harness, goodput, cost per 1M tokens, regression gate |
| `hf-transformers` | 3 | [`hf-transformers/l3-project`](hf-transformers/l3-project) | Ticket classifier: Trainer fine-tuning from YAML, pinned Hub revisions, FastAPI batch inference |
| `fine-tuning-data` | 3 | [`fine-tuning-data/l3-project`](fine-tuning-data/l3-project) | SFT dataset pipeline: filters, leak-free splits, loss mask, Hub publish |
| `peft-lora` | 3 | [`peft-lora/l3-project`](peft-lora/l3-project) | QLoRA-tuned email field extractor with eval, benchmark regression, adapter publishing |
| `preference-tuning` | 3 | [`preference-tuning/l3-project`](preference-tuning/l3-project) | DPO on an SFT model: on-policy pairs, tracked run, win rate, regression gate |
| `pytorch` | 3 | [`pytorch/l3-project`](pytorch/l3-project) | Reproducible PyTorch tabular classifier: checkpoints, resume, sklearn baseline |
| `classical-ml` | 3 | [`classical-ml/l3-project`](classical-ml/l3-project) | Churn scoring: sklearn pipeline, grouped CV, calibration, permutation importance |
| `experiment-tracking` | 3 | [`experiment-tracking/l3-project`](experiment-tracking/l3-project) | Reproducible MLflow runs, Optuna search, alias-based registry and serving |
| `ml-pipelines` | 3 | [`ml-pipelines/l3-project`](ml-pipelines/l3-project) | Retraining pipeline: validate, champion gate, register, batch scoring |
| `model-monitoring` | 3 | [`model-monitoring/l3-project`](model-monitoring/l3-project) | Monitoring service: prediction log, drift, quality checks, alerts, retraining trigger |
| `data-pipelines` | 3 | [`data-pipelines/l3-project`](data-pipelines/l3-project) | Incremental, day-partitioned, orchestrated knowledge-base ingestion from three sources |
| `document-parsing` | 3 | [`document-parsing/l3-project`](document-parsing/l3-project) | Document-to-Markdown converter: page routing, error statuses, eval gate |
| `data-quality` | 3 | [`data-quality/l3-project`](data-quality/l3-project) | Quality layer for a knowledge-base pipeline: checks, ODCS contracts, lineage, quarantine |
| `synthetic-data` | 3 | [`synthetic-data/l3-project`](synthetic-data/l3-project) | Synthetic support dataset: versioned config, provenance, judge filters, baseline comparison |
| `computer-vision-basics` | 3 | [`computer-vision-basics/l3-project`](computer-vision-basics/l3-project) | Marketplace product-photo checker: timm classifier, detector, EXIF-safe endpoint, error report |
| `vision-language-models` | 3 | [`vision-language-models/l3-project`](vision-language-models/l3-project) | Shelf-audit service: VLM JSON with pixel boxes, eval, preprocessing, injection safety |
| `image-generation` | 3 | [`image-generation/l3-project`](image-generation/l3-project) | Product-photo scene generation: pixel-safe inpainting, reproducible metadata, safety, AI marking, report |
| `video-generation` | 3 | [`video-generation/l3-project`](video-generation/l3-project) | Image-to-video ad clip service: queued jobs, reproducible metadata, safety, provenance, config report |
| `multimodal-retrieval` | 3 | [`multimodal-retrieval/l3-project`](multimodal-retrieval/l3-project) | Multimodal product search: CLIP embeddings, VLM captions, RRF, near-duplicates in pgvector |
| `audio-basics` | 3 | [`audio-basics/l3-project`](audio-basics/l3-project) | Audio prep library/CLI: ffmpeg to 16 kHz PCM16, VAD segments, 20 ms frames, report |
| `speech-to-text` | 3 | [`speech-to-text/l3-project`](speech-to-text/l3-project) | Call transcription service: word timestamps, speakers, WER/DER eval, chunked long files |
| `text-to-speech` | 3 | [`text-to-speech/l3-project`](text-to-speech/l3-project) | Streaming reply narration service with normalisation, provider fallback and audio cache |
| `realtime-voice` | 3 | [`realtime-voice/l3-project`](realtime-voice/l3-project) | Appointment-booking voice agent over WebRTC and Twilio with latency and barge-in |
| `ai-product-discovery` | 3 | [`ai-product-discovery/l3-project`](ai-product-discovery/l3-project) | Baseline-vs-model comparison, failure taxonomy, success/kill criteria and error-cost go/no-go tooling |
| `ai-ux` | 3 | [`ai-ux/l3-project`](ai-ux/l3-project) | Helpdesk reply-draft assistant backend: streaming, sources, undo, failure states |
| `ai-product-metrics` | 3 | [`ai-product-metrics/l3-project`](ai-product-metrics/l3-project) | Metrics layer for a deployed AI feature: events, SQL models, scorecard |
| `ai-unit-economics` | 3 | [`ai-unit-economics/l3-project`](ai-unit-economics/l3-project) | Cost per successful task, plan margin, per-user budgets, credits and pricing sensitivity |
| `requirements-scoping` | 3 | [`requirements-scoping/l3-project`](requirements-scoping/l3-project) | Pre-sales package with scoring, estimates, RAID log and email-order POC demo |
| `ai-solution-architecture` | 3 | [`ai-solution-architecture/l3-project`](ai-solution-architecture/l3-project) | Claims-assistant design: NFR checks, cost model, load test, vertical slice |
| `enterprise-integration` | 3 | [`enterprise-integration/l3-project`](enterprise-integration/l3-project) | OIDC sign-in, delegated identity, ACL-synced retrieval, private keyless model access |
| `ai-governance` | 3 | [`ai-governance/l3-project`](ai-governance/l3-project) | Governance pack: AI use-case inventory, risk register and NIST/ISO mapping checks |
| `typescript` | 3 | [`typescript/l3-project`](typescript/l3-project) | Typed LLM backend client: OpenAPI types, Zod, SSE streaming, retry |
| `nextjs` | 3 | [`nextjs/l3-project`](nextjs/l3-project) | Document management app: Server Components, Server Actions, auth, Docker, E2E |
| `ai-sdk-ui` | 3 | [`ai-sdk-ui/l3-project`](ai-sdk-ui/l3-project) | Next.js operations assistant: streaming chat, tools, approvals, cost, tool-selection eval |
| `fullstack-ai-integration` | 3 | [`fullstack-ai-integration/l3-project`](fullstack-ai-integration/l3-project) | Next.js BFF for a knowledge assistant: SSE, service JWT, uploads, tracing |

## Working on an exercise

```bash
cd async-python/l3-project
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
