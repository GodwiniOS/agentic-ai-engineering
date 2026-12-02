# Day 01 — What is an agent harness?

**Date:** 2026-12-03

## What I studied
- The difference between an *agent* (model + loop + tools) and the *harness* (the deterministic code that runs the loop)
- Why side effects and safety checks belong in the harness, not in the prompt
- Cargo workspaces; Rust enums and `match` for modelling agent actions

## What I implemented
- `rust/agent-runtime`: a minimal agent loop with a fake model and an `add` tool, printing each step
- `python/llm-api/harness.py`: the same loop in Python, using Pydantic to type the model's actions
- HospitalOS: Cargo workspace, `hospitalos-harness` crate with `ModelProvider` and `Tool` traits and an `Agent` loop, architecture doc, ADR 0001

## Architecture decisions
- Rust harness in a single monorepo (HospitalOS ADR 0001)
- Day 01 code is synchronous and std-only, so the loop is easy to read; Tokio comes with the API
- Tests use a **scripted model** that replays fixed actions, so harness logic is tested without an LLM

## Problems encountered
- _Write your own: anything that confused you or failed first time._

## Testing
- `cargo test` in `rust/agent-runtime`: 3 passed
- `pytest -q` in `python/llm-api`: 3 passed
- `cargo test --workspace` in HospitalOS: 3 passed (tool then answer, unknown tool rejected, step limit)

## What I learned
- _Write in your own words. Prompt: why can't the model call a tool by itself?_

## Tomorrow (Day 02)
- HospitalOS: Axum API with a `/health` endpoint
- Concept: LLM inference — tokens, sampling, a real model API call
- Rust: ownership and borrowing; Python: type hints

## Related HospitalOS PR
- [HospitalOS PR #1: agent harness skeleton](https://github.com/ABHA-HospitalOS/hospitalos/pull/1)
