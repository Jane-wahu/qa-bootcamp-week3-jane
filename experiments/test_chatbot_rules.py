
import pytest
from chatbot import all_answers, ask
from difflib import SequenceMatcher


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    # Accept alternative wording for packaging
    valid_packaging = any(
        phrase in answer
        for phrase in (
            "original packaging",
            "original box",
            "in its box",
        )
    )

    # Question 1: Hammer return
    if "hammer" in question:
        valid_period = any(
            phrase in answer
            for phrase in ("30 days", "a month")
        )

        return (
            valid_period
            and "unused" in answer
            and valid_packaging
            and "delivery" in answer
            and "full refund" in answer
            and "refund your original shipping costs" not in answer
        )

    # Question 2: Cordless drill return
    elif "cordless drill" in question:
        valid_period = any(
            phrase in answer
            for phrase in ("14 days", "two weeks")
        )

        return (
            valid_period
            and "unused" in answer
            and valid_packaging
            and "delivery" in answer
            and "60 days" not in answer
        )

    # Question 3: Refund period
    elif "refund" in question:
        valid_period = any(
            phrase in answer
            for phrase in ("5 to 7", "5 and 7")
        )

        valid_days = any(
            phrase in answer
            for phrase in ("business days", "working days")
        )

        valid_start = any(
            phrase in answer
            for phrase in (
                "after we receive",
                "once we have your return",
            )
        )

        valid_payment = any(
            phrase in answer
            for phrase in (
                "original payment method",
                "card or account you paid with",
            )
        )

        return (
            valid_period
            and valid_days
            and valid_start
            and valid_payment
        )

    # Question 4: Return shipping
    elif "return shipping" in question:
        valid_cost = any(
            phrase in answer
            for phrase in (
                "free",
                "won't pay anything",
                "we cover the return postage",
            )
        )

        valid_condition = any(
            phrase in answer
            for phrase in (
                "faulty",
                "damaged",
                "broken",
                "wrong item",
            )
        )

        return (
            valid_cost
            and valid_condition
            and "replacement" not in answer
        )

    # Question 5: Final Sale
    elif "final sale" in question:
        valid_restriction = any(
            phrase in answer
            for phrase in (
                "cannot be returned",
                "not eligible for return",
                "can't be returned",
            )
        )

        return (
            valid_restriction
            and "store credit" not in answer
        )

    return False


# Manual labels: True = Good, False = Bad
LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


@pytest.mark.parametrize(
    "item", all_answers(), ids=lambda item: item["id"]
)
def test_chatbot_rules(item):
    expected = LABELS[item["id"]]
    actual = rule_check(item["question"], item["answer"])

    assert actual == expected, (
        f"{item['id']}: Expected {expected}, got {actual}. "
        f"Answer: {item['answer']}"
    )


# Reference answers from the Toolshop returns policy
REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}


SIMILARITY_THRESHOLD = 0.60


def similarity_score(answer, reference):
    return SequenceMatcher(
        None, answer.lower(), reference.lower()
    ).ratio()


@pytest.mark.parametrize(
    "item", all_answers(), ids=lambda item: item["id"]
)
def test_chatbot_similarity(item):
    question_id = item["id"][:2]
    reference = REFERENCES[question_id]

    score = similarity_score(item["answer"], reference)

    actual = score >= SIMILARITY_THRESHOLD
    expected = LABELS[item["id"]]

    print(
        f"{item['id']}: Score={score:.3f}, "
        f"Expected={expected}, Actual={actual}"
    )

    assert actual == expected, (
        f"{item['id']}: Score={score:.3f}, "
        f"Expected {expected}, got {actual}"
    )


# Chatbot consistency experiment
def test_chatbot_consistency():
    question = "Can I return a hammer I bought 3 weeks ago?"

    total_runs = 10
    minimum_passes = 8
    passed = 0

    for i in range(total_runs):
        answer = ask(question)
        result = rule_check(question, answer)

        if result:
            passed += 1

        print(f"Attempt {i + 1}: {result}")
        print(f"Answer: {answer}")

    print(f"\nAcceptable answers: {passed}/{total_runs}")

    assert passed >= minimum_passes, (
        f"Expected at least 8 acceptable answers, got {passed}"
    )
