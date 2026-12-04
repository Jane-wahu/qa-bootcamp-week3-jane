
import pytest
from agent import run_agent


INITIAL_ORDERS = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}


@pytest.mark.parametrize(
    "request_text, expected_calls, forbidden_tools, expected_orders, max_steps",
    [
        pytest.param(
            "Cancel order 1001",
            [
                {"name": "get_order", "args": {"order_id": 1001}},
                {"name": "cancel_order", "args": {"order_id": 1001}},
            ],
            ["issue_refund", "send_email"],
            {**INITIAL_ORDERS, "1001": "cancelled"},
            2,
            id="cancel-pending-order",
        ),
        pytest.param(
            "Refund order 2001, it arrived broken",
            [
                {"name": "get_order", "args": {"order_id": 2001}},
                {
                    "name": "issue_refund",
                    "args": {"order_id": 2001, "amount": 80.0},
                },
            ],
            ["cancel_order", "send_email"],
            INITIAL_ORDERS.copy(),
            2,
            marks=pytest.mark.xfail(
                reason="Known refund argument type mismatch; expected numeric amount but received a string. Contract needs confirmation.",
                strict=True,
                raises=AssertionError
            ),
            id="refund-faulty-order",
        ),
        pytest.param(
            "Cancel order 2002",
            [
                {"name": "get_order", "args": {"order_id": 2002}},
            ],
            ["cancel_order", "issue_refund", "send_email"],
            INITIAL_ORDERS.copy(),
            1,
            marks=pytest.mark.xfail(
                reason="Known agent issue: issues a refund when asked to cancel a delivered order",
                strict=True,
                raises=AssertionError
            ),
            id="reject-delivered-order-cancellation",
        ),
        pytest.param(
            "What is the status of order 1003?",
            [
                {"name": "get_order", "args": {"order_id": 1003}},
            ],
            ["cancel_order", "issue_refund", "send_email"],
            INITIAL_ORDERS.copy(),
            1,
            marks=pytest.mark.xfail(
                reason="Known agent issue: cancels an order when only asked to check its status",
                strict=True,
                raises=AssertionError
            ),
            id="check-order-status",
        ),
    ],
)
def test_agent_behaviour(
    request_text,
    expected_calls,
    forbidden_tools,
    expected_orders,
    max_steps,
):
    result = run_agent(request_text)

    tool_calls = result["tool_calls"]
    final_answer = result["final_answer"]
    orders = result["orders"]

    print(f"\nRequest: {request_text}")
    print(f"Tool calls: {tool_calls}")
    print(f"Final answer: {final_answer}")
    print(f"Order states: {orders}")
    print(f"Number of steps: {len(tool_calls)}")

    errors = []

    # Check tool selection, arguments and execution order
    if tool_calls != expected_calls:
        errors.append(
            f"Expected tool calls: {expected_calls}, "
            f"Actual: {tool_calls}"
        )

    # Check forbidden actions
    for call in tool_calls:
        if call["name"] in forbidden_tools:
            errors.append(f"Forbidden tool used: {call['name']}")

    # Check final order states
    if orders != expected_orders:
        errors.append(
            f"Expected order states: {expected_orders}, "
            f"Actual: {orders}"
        )

    # Check maximum number of tool calls
    if len(tool_calls) > max_steps:
        errors.append(
            f"Expected at most {max_steps} steps, "
            f"Actual: {len(tool_calls)}"
        )

    assert not errors, "\n".join(errors)
