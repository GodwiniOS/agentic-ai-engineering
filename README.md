# Agentic AI Engineering — learning in public

A 30-day record of learning agentic AI systems engineering by building **[HospitalOS](https://github.com/ABHA-HospitalOS/hospitalos)**, an open-source multi-agent healthcare platform.

Every day: one concept, one working experiment (Rust and/or Python), one log entry with what actually worked and what didn't.

## Layout

| Path | Contents |
|---|---|
| [`LEARNING_ROADMAP.md`](LEARNING_ROADMAP.md) | The 30-day plan |
| [`PROGRESS.md`](PROGRESS.md) | Daily status table |
| [`daily-logs/`](daily-logs/) | One file per day |
| [`concepts/`](concepts/) | Notes on agent architecture concepts |
| [`rust/`](rust/) | Rust exercises and runtime experiments |
| [`python/`](python/) | Python LLM and evaluation experiments |

## Run the experiments

```bash
pip install pydantic pytest mypy
cd rust/agent-runtime && cargo test && cargo run           # Day 01
cd rust/ownership && cargo test                            # Day 02
cd python/llm-api && pytest -q && python harness.py        # Day 01
cd python/llm-inference && pytest -q && python sampling.py # Day 02
```

## Rules I follow

- No empty commits or fake activity
- Nothing is marked "tested" unless the tests ran
- No credentials or patient data, ever
- Experiments live here; product code lives in HospitalOS
