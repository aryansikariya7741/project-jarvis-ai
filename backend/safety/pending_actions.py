import uuid
from datetime import datetime, timedelta


PENDING_ACTIONS = {}


PENDING_ACTION_EXPIRY_MINUTES = 10


def create_pending_action(user_message: str, intent_result: dict, safety_result: dict):
    """
    Stores a risky action temporarily until user confirms or cancels.
    """

    action_id = str(uuid.uuid4())

    expires_at = datetime.utcnow() + timedelta(minutes=PENDING_ACTION_EXPIRY_MINUTES)

    PENDING_ACTIONS[action_id] = {
        "action_id": action_id,
        "user_message": user_message,
        "intent_result": intent_result,
        "safety_result": safety_result,
        "created_at": datetime.utcnow().isoformat(),
        "expires_at": expires_at.isoformat(),
        "status": "pending_confirmation"
    }

    return PENDING_ACTIONS[action_id]


def get_pending_action(action_id: str):
    """
    Gets a pending action if it exists and has not expired.
    """

    pending_action = PENDING_ACTIONS.get(action_id)

    if not pending_action:
        return None

    expires_at = datetime.fromisoformat(pending_action["expires_at"])

    if datetime.utcnow() > expires_at:
        pending_action["status"] = "expired"
        PENDING_ACTIONS.pop(action_id, None)
        return None

    return pending_action


def approve_pending_action(action_id: str):
    """
    Marks a pending action as approved.
    """

    pending_action = get_pending_action(action_id)

    if not pending_action:
        return None

    pending_action["status"] = "approved"
    return pending_action


def cancel_pending_action(action_id: str):
    """
    Cancels a pending action.
    """

    pending_action = PENDING_ACTIONS.get(action_id)

    if not pending_action:
        return None

    pending_action["status"] = "cancelled"
    PENDING_ACTIONS.pop(action_id, None)

    return pending_action


def remove_pending_action(action_id: str):
    """
    Removes a pending action from memory.
    """

    return PENDING_ACTIONS.pop(action_id, None)


def list_pending_actions():
    """
    Returns all pending actions.
    """

    return list(PENDING_ACTIONS.values())