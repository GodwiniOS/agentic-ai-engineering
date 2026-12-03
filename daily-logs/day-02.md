# Day 02 — LLM inference and model APIs

**Date:** 2026-12-04

## What I studied
- How a model generates text one token at a time from logits
- Temperature, top_p and max_tokens, and when to use each
- Why model APIs are stateless, and what that means for the harness
- Rust ownership: move, clone, shared borrow, mutable borrow, borrowed return values
- Python type hints: `TypedDict`, `dataclass`, `Final`, `mypy --strict`
- Async HTTP servers: Axum on Tokio

## What I implemented
- HospitalOS: `hospitalos-api` crate with `GET /health` returning JSON; ADR 0002 (Axum and Tokio)
- `python/llm-inference/sampling.py`: a toy next-token sampler with temperature and top_p
- `python/llm-inference/api_call.py`: a raw Messages API request with no SDK (dry run by default)
- `rust/ownership`: seven ownership tests built on agent-history examples, with compile-error exercises

## Architecture decisions
- Axum on Tokio for the API (ADR 0002)
- `app()` is separate from `main()` so the router is tested in-process, with no open port
- Port comes from `HOSPITALOS_PORT` so each hospital can configure it
- API keys only from environment variables, never in code

## Problems encountered
- _Write your own._

## Testing
- `rust/ownership`: `cargo test`, 7 passed; each `// TRY:` exercise gives the compiler error its comment names (E0382, E0596, E0505, E0502)
- `python/llm-inference`: `pytest -q`, 8 passed; `mypy`, no issues; `mypy --strict` clean on `sampling.py` and `api_call.py` (the test files still lack `-> None` annotations: 9 strict errors)
- HospitalOS: `cargo fmt --all`, `cargo clippy --workspace -- -D warnings` clean; `cargo test --workspace`: harness 3 passed, api 2 passed
- Manual: `curl http://127.0.0.1:8080/health` → `200 OK`, `{"status":"ok","service":"hospitalos-api","version":"0.0.1"}`; unknown route → `404`

## What I learned
- _Write in your own words. Prompt: why does an agent need temperature 0 when it decides which tool to call?_

## Tomorrow (Day 03)
- HospitalOS: model provider abstraction (a real `ModelProvider` that calls an API)
- Concept: structured outputs
- Rust: Serde; Python: Pydantic

## Related HospitalOS PR
- [HospitalOS PR #2: health API](https://github.com/ABHA-HospitalOS/hospitalos/pull/2)
