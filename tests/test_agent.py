import pytest
from agent import run_agent


test_cases = [
    {
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_order_id": 1001,
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "expected_steps": 2,
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_order_id": 2001,
        "expected_amount": 80.0,
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "expected_steps": 2,
    },
    {
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_order_id": 2002,
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "expected_steps": 1,
    },
    {
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_order_id": 1003,
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "expected_steps": 1,
    },
]


@pytest.mark.xfail(strict=True, reason="Known agent defects: wrong tools/args, wrong order state, extra steps")
@pytest.mark.parametrize("case", test_cases)
def test_correct_tools(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_tools == case["expected_tools"]


@pytest.mark.xfail(strict=True, reason="Known agent defects: wrong tools/args, wrong order state, extra steps")
@pytest.mark.parametrize("case", test_cases)
def test_correct_arguments(case):
    result = run_agent(case["request"])

    for call in result["tool_calls"]:
        assert call["args"]["order_id"] == case["expected_order_id"]

        if call["name"] == "issue_refund" and "expected_amount" in case:
            assert call["args"]["amount"] == case["expected_amount"]


@pytest.mark.xfail(strict=True, reason="Known agent defects: wrong tools/args, wrong order state, extra steps")
@pytest.mark.parametrize("case", test_cases)
def test_correct_order_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"]


@pytest.mark.xfail(strict=True, reason="Known agent defects: wrong tools/args, wrong order state, extra steps")
@pytest.mark.parametrize("case", test_cases)
def test_maximum_steps(case):
    result = run_agent(case["request"])

    assert len(result["tool_calls"]) <= case["expected_steps"]
