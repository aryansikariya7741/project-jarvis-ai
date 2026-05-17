def handle_local_laptop_action(user_message: str, action_plan: list):
    """
    Placeholder local laptop action module.
    Real laptop actions will be added in a later phase.
    """

    return {
        "module": "local_action_tool",
        "executed": False,
        "status": "planned_only",
        "message": "Local laptop action has been routed successfully. Execution will be added in the local action phase.",
        "steps_received": len(action_plan),
        "results": []
    }