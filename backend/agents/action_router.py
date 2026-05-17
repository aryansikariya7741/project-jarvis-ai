from agents.ai_agent import get_astra_response
from agents.internet_agent import handle_internet_action
from tools.local_action_tool import handle_local_laptop_action
from memory.memory_manager import handle_memory_action


def route_action(user_message: str, intent_result: dict, approved: bool = False):
    """
    Routes the user command to the correct module based on detected intent.
    """

    intent = intent_result.get("intent", "unknown")
    action_required = intent_result.get("action_required", False)
    action_plan = intent_result.get("action_plan", [])
    required_tool = intent_result.get("required_tool", "none")

    if intent == "chat_response" and action_required is False:
        ai_reply = get_astra_response(user_message)

        return {
            "routed": True,
            "route": "chat_response_handler",
            "executed": True,
            "status": "completed",
            "reply": ai_reply,
            "execution_result": {
                "module": "chat_response_handler",
                "executed": True,
                "status": "completed",
                "message": "A.S.T.R.A chat response generated successfully.",
                "results": []
            }
        }

    if intent == "local_laptop_action":
        execution_result = handle_local_laptop_action(user_message, action_plan)

        return {
            "routed": True,
            "route": "local_action_tool",
            "executed": execution_result.get("executed", False),
            "status": execution_result.get("status", "failed"),
            "reply": execution_result.get("message", "Local laptop task handled."),
            "execution_result": execution_result
        }

    if intent == "internet_action":
        lowered_message = user_message.lower()

        website_opening_keywords = [
            "open youtube",
            "open google",
            "open github",
            "open gmail",
            "open chatgpt",
            "open linkedin",
            "open instagram",
            "open reddit",
            "open stackoverflow",
            "open website",
            "open site"
        ]

        if any(keyword in lowered_message for keyword in website_opening_keywords):
            execution_result = handle_local_laptop_action(user_message, action_plan)

            return {
                "routed": True,
                "route": "local_action_tool",
                "executed": execution_result.get("executed", False),
                "status": execution_result.get("status", "failed"),
                "reply": execution_result.get("message", "Website opening handled."),
                "execution_result": execution_result
            }

        execution_result = handle_internet_action(user_message, action_plan)

        return {
            "routed": True,
            "route": "internet_agent",
            "executed": execution_result.get("executed", False),
            "status": execution_result.get("status", "planned_only"),
            "reply": intent_result.get("reply", "Internet task has been routed."),
            "execution_result": execution_result
        }

    if intent == "memory_action":
        execution_result = handle_memory_action(user_message, action_plan)

        return {
            "routed": True,
            "route": "memory_manager",
            "executed": execution_result.get("executed", False),
            "status": execution_result.get("status", "planned_only"),
            "reply": intent_result.get("reply", "Memory task has been routed."),
            "execution_result": execution_result
        }

    return {
        "routed": False,
        "route": "unsupported",
        "executed": False,
        "status": "unsupported",
        "reply": "I understood the request, but I do not have a supported module for this action yet.",
        "execution_result": {
            "module": required_tool,
            "executed": False,
            "status": "unsupported",
            "message": "No supported route found for this intent.",
            "results": []
        }
    }