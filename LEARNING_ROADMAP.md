# 30-day learning roadmap

Each day pairs a concept with HospitalOS work and a Rust/Python exercise. The plan bends to reality, so changes are logged in `PROGRESS.md`.

## Week 1 — LLM fundamentals, Rust foundation, first agent

| Day | Agentic AI concept | HospitalOS | Rust / Python |
|---|---|---|---|
| 01 | What is an agent harness? | Architecture, repo setup, harness skeleton | Cargo workspace; Python env |
| 02 | LLM inference and model APIs | Axum API + `/health` | Ownership; Python typing |
| 03 | Structured outputs | Model provider abstraction | Serde; Pydantic |
| 04 | Function calling | Typed tool registry | Traits; Python async |
| 05 | Context engineering | Synthetic patient dataset | PostgreSQL integration |
| 06 | Agent execution lifecycle | Patient lookup skill | Error handling and tests |
| 07 | Week review | First working patient-lookup agent | Refactor and docs |

## Week 2 — Harness, tool registry, multi-agent orchestration

| Day | Focus |
|---|---|
| 08 | Async loop on Tokio; cancellation and timeouts |
| 09 | Tool schemas (JSON Schema) and input validation |
| 10 | Retries, error classes, idempotency |
| 11 | Orchestrator–worker pattern |
| 12 | Agent-to-agent handoff and shared state |
| 13 | MCP: exposing HospitalOS tools over MCP |
| 14 | Week review: two cooperating agents |

## Week 3 — Memory, RAG, evaluation, observability

| Day | Focus |
|---|---|
| 15 | Short-term vs long-term memory |
| 16 | Embeddings and vector search |
| 17 | RAG over synthetic hospital SOPs |
| 18 | Evaluation datasets and graders |
| 19 | Regression evals in CI |
| 20 | Tracing (OpenTelemetry) and cost metrics |
| 21 | Week review: measured agent quality |

## Week 4 — Security, HIS integration, deployment

| Day | Focus |
|---|---|
| 22 | Threat model: prompt injection, tool misuse |
| 23 | Authorisation layer and human approval for writes |
| 24 | HIS connector SDK design |
| 25 | Mock HIS + outcome verification |
| 26 | FHIR resources and ABDM concepts |
| 27 | Containerised on-premises deployment |
| 28 | Load and failure testing |
| 29 | Documentation and demo |
| 30 | Retrospective and next 30 days |
