# LLM inference and model APIs

## What happens when a model "answers"

A model does not write a reply in one go. It produces **one token at a time**, and each new token is fed back in to predict the next one.

```
prompt tokens ─▶ model ─▶ a score (logit) for EVERY token in the vocabulary
                                │
                     softmax(score / temperature)  → probabilities
                                │
                     top_p filter → drop the unlikely tail
                                │
                     sample one token ─▶ append it ─▶ repeat
                                │
                     stop at an end token or max_tokens
```

## Vocabulary

| Term | Meaning | Why the harness cares |
|---|---|---|
| Token | A chunk of text, roughly ¾ of an English word | You pay per token, in and out |
| Context window | Max tokens the model can see at once (prompt + output) | History must fit, or be trimmed or summarised |
| Logit | The raw score for one candidate token | Hidden by APIs, but drives everything |
| Temperature | Divides logits before softmax. 0 = always the top token; higher = more varied | Use 0 for tools and data extraction, where you want repeatable output |
| top_p | Keep only the most likely tokens covering p of the probability | Cuts nonsense without making output rigid |
| max_tokens | Hard cap on output length | Controls cost and runaway answers |
| Stop reason | Why generation ended (finished, hit max_tokens, wants a tool) | The harness branches on it |

## Model APIs are stateless

Every request carries the **whole** conversation. The model remembers nothing between calls. "Memory" is the harness choosing what to re-send. That is why Day 01's `history: Vec<Message>` exists, and why context engineering (Day 05) matters.

## A request in its simplest form

```json
{
  "model": "claude-haiku-5-5",
  "system": "You are a concise assistant.",
  "messages": [{"role": "user", "content": "..."}],
  "max_tokens": 200,
  "temperature": 0
}
```

The response includes the generated content, a stop reason, and token usage (what you are billed for).

## For HospitalOS

- Low temperature for anything that triggers actions: same input should give the same decision.
- Never send real patient data to an external API without a legal basis and hospital approval. Synthetic data only during development.
- Token usage must be logged per run, to report cost to a hospital.

## Questions to explore next

- How does the API represent a request to call a tool (Day 04)?
- How can the output be forced into a schema rather than free text (Day 03)?
