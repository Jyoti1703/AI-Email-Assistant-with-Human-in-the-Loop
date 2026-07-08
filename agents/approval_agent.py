from langgraph.types import interrupt


def approval_node(state):

    decision = interrupt(
        {
            "subject": state["subject"],
            "body": state["body"],
            "review": state["review"],
            "message": "Approve this email?"
        }
    )

    return {
        "decision": decision
    }