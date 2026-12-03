
import pytest
from chatbot.bot import all_answers, ask
from difflib import SequenceMatcher


returns_policy = {
    "1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "3": "Items marked Final Sale cannot be returned.",
    "4": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "5": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping."
}

references = {
    1: returns_policy["1"],
    2: returns_policy["2"],
    3: returns_policy["4"],
    4: returns_policy["5"],
    5: returns_policy["3"]
}


def similarity_check(answer, reference):
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()
    if 'return' in question:
        if any(x in question for x in ['powertools', 'drills', 'saws', 'sanders']) and ('2 weeks' in question or '14 days' in question):
            return ('unused' in answer or 'original packaging' in answer) and 'within 14 days' in answer
        elif 'final sale' in question and ('no' in answer or 'cannot' in answer or 'not' in answer):
            return True
        elif 'shipping' in question and 'broken' in question and 'within 30 days' in answer and ('unused' in answer or 'original packaging' in answer):
            return True
        else:
            return 'within 30 days' in answer
    elif 'refund' in question:
        return ('final sale' in question and any(x in answer for x in ['no', 'cannot', 'not'])) or ('within' in answer and '5 to 7 business days' in answer)

    return False


labels = {
    "q1c": False,
    "q1a": True,
    "q1d": False,
    "q1b": True,
    "q2b": True,
    "q2d": False,
    "q2a": True,
    "q2c": False,
    "q3d": True,
    "q3c": False,
    "q3b": True,
    "q3a": True,
    "q4a": True,
    "q4c": False,
    "q4d": False,
    "q4b": False,
    "q5c": False,
    "q5b": True,
    "q5a": True,
    "q5d": False,
}

@pytest.mark.parametrize("item", all_answers())
def test_rule_check(item):
    expected = labels[item["id"]]
    actual = rule_check(item["question"], item["answer"])

    assert actual == expected, f'{item['id']}'

    question_number = int(item["id"][1])
    reference = references[question_number]

    score = similarity_check(item["answer"], reference)

    threshold = 0.5
    similarity_actual = score >= threshold

    print(
        f'{item["id"]}: '
        f'Similarity={score:.3f}, '
        f'Passed={similarity_actual}'
    )


def test_question_1_reliability():
    question = all_answers()[0]["question"]

    passed = 0

    for _ in range(10):
        answer = ask(question)
        if rule_check(question, answer):
            passed += 1

    assert passed >= 8, f"Only {passed}/10 answers passed"
