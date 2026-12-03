"""Day 02 experiment: what a real LLM API call looks like, with no SDK.

Uses only the standard library so you can see the raw HTTP request.
By default it is a DRY RUN: it prints the request and sends nothing.
To actually call the API, set an environment variable (never put keys in code):

    export ANTHROPIC_API_KEY=...      # PowerShell: $env:ANTHROPIC_API_KEY="..."
    python api_call.py --send

Key lessons:
- The API is STATELESS: you send the whole conversation every time.
  "Memory" is just the harness re-sending history.
- You pay per token, in AND out. max_tokens caps the output.
- temperature here is the same knob as in sampling.py.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from typing import Any, TypedDict

API_URL = "https://api.anthropic.com/v1/messages"
MODEL = "claude-haiku-5-5"


class ChatMessage(TypedDict):
    role: str  # "user" or "assistant"
    content: str


def build_request(
    messages: list[ChatMessage],
    system: str,
    max_tokens: int = 200,
    temperature: float = 0.0,
) -> dict[str, Any]:
    if not messages or messages[0]["role"] != "user":
        raise ValueError("conversation must start with a user message")
    return {
        "model": MODEL,
        "system": system,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
    }


def send(body: dict[str, Any], api_key: str) -> dict[str, Any]:
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode(),
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        result: dict[str, Any] = json.load(resp)
        return result


def main() -> None:
    history: list[ChatMessage] = [
        {"role": "user", "content": "In one sentence: what does a hospital triage nurse do?"},
    ]
    body = build_request(history, system="You are a concise assistant. Use synthetic examples only.")
    print("REQUEST BODY:\n" + json.dumps(body, indent=2))

    if "--send" not in sys.argv:
        print("\nDry run. Add --send (with ANTHROPIC_API_KEY set) to call the API.")
        return
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("ANTHROPIC_API_KEY is not set")

    reply = send(body, key)
    text = "".join(b.get("text", "") for b in reply.get("content", []))
    print("\nREPLY:", text)
    print("USAGE:", reply.get("usage"))  # input_tokens / output_tokens = what you pay for


if __name__ == "__main__":
    main()
