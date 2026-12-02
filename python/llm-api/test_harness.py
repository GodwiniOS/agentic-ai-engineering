import pytest

from harness import ToolCall, run


def test_loop_reaches_answer():
    assert run("What is 17 + 25?") == "The total is 42."


def test_unknown_tool_rejected():
    with pytest.raises(ValueError):
        run("x", model=lambda h: ToolCall(name="rm_rf", input=""))


def test_step_limit():
    with pytest.raises(RuntimeError):
        run("What is 17 + 25?", max_steps=1)
