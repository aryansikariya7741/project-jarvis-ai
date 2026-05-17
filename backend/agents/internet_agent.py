def handle_internet_action(user_message: str, action_plan: list):
    """
    Placeholder internet agent.
    Real browser/search execution will be added in a later phase.
    """

    return {
        "module": "internet_agent",
        "executed": False,
        "status": "planned_only",
        "message": "Internet action has been routed successfully. Execution will be added in the internet agent phase.",
        "steps_received": len(action_plan),
        "results": []
    }