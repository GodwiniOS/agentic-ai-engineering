"""Day 01 experiment: the same minimal agent loop as rust/agent-runtime, in Python.

Pydantic models make the model's output a validated structure instead of free text,
which is the idea behind structured outputs (Day 03).
Run: python harness.py    Test: pytest -q
"""
from __future__ import annotations

from typing import Callable, Literal, Union

from pydantic import BaseModel


class ToolCall(BaseModel):
    kind: Literal["tool"] = "tool"
    name: str
    input: str


class FinalAnswer(BaseModel):
    kind: Literal["answer"] = "answer"
    text: str


Action = Union[ToolCall, FinalAnswer]
Model = Callable[[list[str]], Action]

TOOLS: dict[str, Callable[[str], str]] = {
    "add": lambda s: str(sum(int(x) for x in s.split())),
}


def fake_model(history: list[str]) -> Action:
    last = history[-1]
    if last.startswith("user:"):
        return ToolCall(name="add", input="17 25")
    if last.startswith("tool[add]: "):
        return FinalAnswer(text=f"The total is {last.removeprefix('tool[add]: ')}.")
    return FinalAnswer(text="I don't know.")


def run(task: str, model: Model = fake_model, max_steps: int = 5) -> str:
    history = [f"user: {task}"]
    for step in range(1, max_steps + 1):
        action = model(history)
        print(f"step {step}: model -> {action!r}")
        if isinstance(action, FinalAnswer):
            return action.text
        if action.name not in TOOLS:
            raise ValueError(f"unknown tool {action.name!r}")
        history.append(f"tool[{action.name}]: {TOOLS[action.name](action.input)}")
    raise RuntimeError(f"no answer within {max_steps} steps")


if __name__ == "__main__":
    print("final:", run("What is 17 + 25?"))
