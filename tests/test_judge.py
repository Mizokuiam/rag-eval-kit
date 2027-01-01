import pytest

from rag_eval_kit.core import evaluate_faithfulness, evaluate_relevancy


@pytest.mark.parametrize(
    "reply, score",
    [
        (" supported\n", 1.0),
        ("UNSUPPORTED", 0.0),
        ("not supported", None),
        ("SUPPORTED or UNSUPPORTED", None),
        ("", None),
    ],
)
def test_faithfulness_requires_one_verdict(reply, score):
    assert evaluate_faithfulness("q", ["fact"], "a", lambda _: reply) == score


@pytest.mark.parametrize(
    "reply, score",
    [
        (" relevant ", 1.0),
        ("irrelevant", 0.0),
        ("not relevant", None),
        ("irrelevant or relevant", None),
        ("", None),
    ],
)
def test_relevancy_requires_one_verdict(reply, score):
    assert evaluate_relevancy("q", "a", lambda _: reply) == score
