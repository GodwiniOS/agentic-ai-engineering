import pytest

from api_call import MODEL, build_request


def test_request_contains_whole_history():
    history = [
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": "hello"},
        {"role": "user", "content": "and again"},
    ]
    body = build_request(history, system="s")
    assert body["messages"] == history  # stateless: every turn re-sends everything
    assert body["model"] == MODEL
    assert body["temperature"] == 0.0


def test_must_start_with_user():
    with pytest.raises(ValueError):
        build_request([{"role": "assistant", "content": "x"}], system="s")
    with pytest.raises(ValueError):
        build_request([], system="s")
