RISKY_KEYWORDS = [
    "delete",
    "remove",
    "erase",
    "wipe",
    "clear",
    "format",
    "shutdown",
    "restart",
    "reboot",
    "sleep",
    "lock",
    "logout",
    "log out",
    "run command",
    "execute command",
    "terminal command",
    "shell command",
    "install",
    "uninstall",
    "send email",
    "send message",
    "send whatsapp",
    "send sms",
    "rename",
    "move file",
    "move folder",
    "edit file",
    "modify file",
    "overwrite",
    "system settings",
    "change settings",
]


SAFE_LOCAL_ACTIONS = [
    "open_website",
    "open_application",
    "open_folder",
    "create_folder",
    "create_file",
]


RISKY_LOCAL_ACTIONS = [
    "delete_file",
    "delete_folder",
    "rename_file",
    "rename_folder",
    "move_file",
    "move_folder",
    "edit_file",
    "run_terminal_command",
    "install_software",
    "shutdown_system",
    "restart_system",
    "send_email",
    "send_message",
]


def contains_risky_keywords(user_message: str):
    text = user_message.lower().strip()

    matched_keywords = []

    for keyword in RISKY_KEYWORDS:
        if keyword in text:
            matched_keywords.append(keyword)

    return matched_keywords


def check_action_safety(user_message: str, intent_result: dict):
    """
    Checks whether a user command/action plan is safe to execute directly.
    """

    intent = intent_result.get("intent", "unknown")
    action_required = intent_result.get("action_required", False)
    action_plan = intent_result.get("action_plan", [])

    risky_keywords = contains_risky_keywords(user_message)

    if intent == "chat_response" and action_required is False:
        return {
            "safe": True,
            "requires_confirmation": False,
            "risk_level": "none",
            "reason": "Normal chat response does not require action execution.",
            "matched_keywords": [],
            "blocked": False
        }

    if risky_keywords:
        return {
            "safe": False,
            "requires_confirmation": True,
            "risk_level": "high",
            "reason": "The command contains risky action keywords and requires user confirmation.",
            "matched_keywords": risky_keywords,
            "blocked": False
        }

    for step in action_plan:
        tool = str(step.get("tool", "")).lower()
        title = str(step.get("title", "")).lower()
        description = str(step.get("description", "")).lower()

        combined = f"{tool} {title} {description}"

        for keyword in RISKY_KEYWORDS:
            if keyword in combined:
                return {
                    "safe": False,
                    "requires_confirmation": True,
                    "risk_level": "high",
                    "reason": "The generated action plan contains risky steps and requires user confirmation.",
                    "matched_keywords": [keyword],
                    "blocked": False
                }

    return {
        "safe": True,
        "requires_confirmation": False,
        "risk_level": "low",
        "reason": "No risky action detected.",
        "matched_keywords": [],
        "blocked": False
    }