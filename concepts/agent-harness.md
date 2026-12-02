# What is an agent harness?

An **agent** = a model + a loop + tools. The **harness** is everything in that sentence except the model: the deterministic code that runs the loop.

```
task ─▶ [ build context ] ─▶ model ─▶ proposed action
              ▲                              │
              │                    ┌─────────┴─────────┐
              │                    ▼                   ▼
              │               tool call          final answer ─▶ done
              │                    │
              │      harness checks: known tool? allowed? within limits?
              │                    │
              └──── append result ◀┘
```

## What the harness is responsible for

| Responsibility | Why it matters | In my Day 01 code |
|---|---|---|
| Running the loop | Models answer one turn at a time; something must call them again | `for step in 1..=max_steps` |
| Building context | The model only knows what is in the history it is sent | `history: Vec<…>` |
| Tool dispatch | The model emits *text describing* a call; code performs it | `match action` |
| Validation | Reject unknown or malformed actions | `UnknownTool` error |
| Limits | Stop runaway loops and cost | `max_steps` |
| Tracing | Audit and debugging | returned `history` |
| Authorisation | Decide what the agent may do | *not yet, needed before any write tool* |

## Key insight

The model never *does* anything. It only produces output. All side effects happen in harness code, so **safety lives in the harness**, not in the prompt.

## Questions to explore next

- How does a real API represent tool calls (JSON schema in, structured call out)?
- Where should retries live: model errors vs tool errors?
- How does context grow, and when must it be trimmed or summarised?
