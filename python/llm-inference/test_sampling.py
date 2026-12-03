import math
import random

import pytest

from sampling import LOGITS, greedy, sample, softmax, top_p_filter


def test_softmax_sums_to_one():
    assert math.isclose(sum(softmax(LOGITS).values()), 1.0)


def test_low_temperature_sharpens():
    assert softmax(LOGITS, 0.5)["normal"] > softmax(LOGITS, 1.0)["normal"] > softmax(LOGITS, 2.0)["normal"]


def test_greedy_is_deterministic():
    assert greedy(LOGITS) == "normal"


def test_top_p_drops_the_tail():
    kept = top_p_filter(softmax(LOGITS), 0.9)
    assert "banana" not in kept
    assert math.isclose(sum(kept.values()), 1.0)


def test_same_seed_same_output():
    a = [sample(LOGITS, rng=random.Random(1)).token for _ in range(5)]
    b = [sample(LOGITS, rng=random.Random(1)).token for _ in range(5)]
    assert a == b


def test_invalid_settings_rejected():
    with pytest.raises(ValueError):
        softmax(LOGITS, 0)
    with pytest.raises(ValueError):
        top_p_filter(softmax(LOGITS), 0)
