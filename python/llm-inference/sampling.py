"""Day 02 experiment: how an LLM picks its next token.

A real model outputs one score (a *logit*) for every token in its vocabulary.
The harness-side settings `temperature` and `top_p` turn those scores into a choice.
This toy uses a 6-word vocabulary so you can see every number.

Run:   python sampling.py
Test:  pytest -q
Types: mypy --strict sampling.py
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Final

# Pretend logits after the prompt "The patient's blood pressure is ..."
LOGITS: Final[dict[str, float]] = {
    "normal": 3.0,
    "high": 2.5,
    "low": 1.8,
    "stable": 1.2,
    "elevated": 0.9,
    "banana": -2.0,
}


@dataclass(frozen=True)
class Choice:
    token: str
    probability: float


def softmax(logits: dict[str, float], temperature: float = 1.0) -> dict[str, float]:
    """Turn raw scores into probabilities that sum to 1.

    Dividing by temperature before exp():
      temperature < 1 → sharper (the top token dominates)
      temperature > 1 → flatter (unlikely tokens get more chance)
    """
    if temperature <= 0:
        raise ValueError("temperature must be > 0; use greedy() for temperature 0")
    scaled = {t: s / temperature for t, s in logits.items()}
    peak = max(scaled.values())  # subtract max for numerical stability
    exps = {t: math.exp(s - peak) for t, s in scaled.items()}
    total = sum(exps.values())
    return {t: e / total for t, e in exps.items()}


def greedy(logits: dict[str, float]) -> str:
    """Temperature 0: always pick the highest score. Deterministic."""
    return max(logits, key=lambda t: logits[t])


def top_p_filter(probs: dict[str, float], top_p: float) -> dict[str, float]:
    """Nucleus sampling: keep the smallest set of top tokens whose probability adds up
    to at least top_p, then renormalise. Cuts off the long tail of nonsense tokens."""
    if not 0 < top_p <= 1:
        raise ValueError("top_p must be in (0, 1]")
    kept: dict[str, float] = {}
    running = 0.0
    for token, p in sorted(probs.items(), key=lambda kv: kv[1], reverse=True):
        kept[token] = p
        running += p
        if running >= top_p:
            break
    total = sum(kept.values())
    return {t: p / total for t, p in kept.items()}


def sample(
    logits: dict[str, float],
    temperature: float = 1.0,
    top_p: float = 1.0,
    rng: random.Random | None = None,
) -> Choice:
    rng = rng or random.Random()
    probs = top_p_filter(softmax(logits, temperature), top_p)
    tokens = list(probs)
    token = rng.choices(tokens, weights=[probs[t] for t in tokens], k=1)[0]
    return Choice(token=token, probability=probs[token])


def _show(title: str, probs: dict[str, float]) -> None:
    print(f"\n{title}")
    for token, p in sorted(probs.items(), key=lambda kv: kv[1], reverse=True):
        print(f"  {token:<9} {p:6.1%} {'#' * round(p * 40)}")


if __name__ == "__main__":
    print('Prompt: "The patient\'s blood pressure is ..."')
    print(f"greedy (temperature 0) → {greedy(LOGITS)}")
    for temp in (0.5, 1.0, 2.0):
        _show(f"temperature {temp}", softmax(LOGITS, temp))
    _show("temperature 1.0, top_p 0.9", top_p_filter(softmax(LOGITS, 1.0), 0.9))

    rng = random.Random(7)
    draws = [sample(LOGITS, temperature=1.0, rng=rng).token for _ in range(10)]
    print(f"\n10 samples at temperature 1.0: {draws}")
