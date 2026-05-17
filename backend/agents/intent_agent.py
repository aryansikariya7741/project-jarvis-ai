import json
import re
from agents.ai_agent import call_ollama_model


INTENT_SYSTEM_PROMPT = """
You are the intent detection and action planning brain of JARVIS.

Your job:
1. Understand the user's command.
2. Classify the intent.
3. Decide whether an action is required.
4. If action is required, create a clear sequential roadmap.
5. Return ONLY valid JSON. Do not include markdown. Do not include explanations outside JSON.

Intent categories:
- chat_response: normal conversation, explanation, doubt solving, coding help, study help.
- internet_action: requires web search, current information, online lookup, news, weather, research, browsing content, fetching online data.
- local_laptop_action: requires opening apps, opening websites in browser, opening folders, creating folders, or creating safe files.- memory_action: saving, recalling, updating, or deleting user memory.
- unknown: unclear or unsupported request.
- File creation is allowed only for safe file types like .txt, .md, .py, .js, .jsx, .html, .css, .json, .csv, and .log.
- File editing, deleting, moving, renaming, shutdown, send email, install software, and terminal commands are not supported yet.

Rules:
- If the user is only asking a question, use chat_response.
- If the user asks to create a file, use local_laptop_action.
- If the user asks to open an app, website, folder, or file, use local_laptop_action.
- If the user asks to search, research, fetch latest/current information, browse content, or get online data, use internet_action.
- If the user asks to remember something, use memory_action.
- If action_required is true, action_plan must contain clear sequential steps.
- Do not claim actions are completed. Only plan them.
- Keep action_plan practical and safe.
- Risky actions like delete, shutdown, send email, install software, run terminal command must mention confirmation required.
- Return valid JSON only.

JSON format:
{
  "intent": "chat_response | internet_action | local_laptop_action | memory_action | unknown",
  "action_required": true/false,
  "reply": "short response to user",
  "action_plan": [
    {
      "step": 1,
      "title": "short step title",
      "description": "what will happen in this step",
      "tool": "suggested tool/module name",
      "status": "planned"
    }
  ],
  "required_tool": "none | internet_agent | local_action_router | memory_manager | clarification",
  "confidence": 0.0
}
"""


def extract_json(text: str):
    """
    Extracts JSON safely even if the model accidentally adds extra text.
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    return {
        "intent": "unknown",
        "action_required": False,
        "reply": "I could not understand that clearly. Can you rephrase your command?",
        "action_plan": [],
        "required_tool": "clarification",
        "confidence": 0.0
    }


def detect_intent_and_plan(user_message: str):
    """
    Uses local Ollama model to classify user intent and create an action roadmap.
    """

    messages = [
        {
            "role": "system",
            "content": INTENT_SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    raw_response = call_ollama_model(messages, temperature=0.2)

    parsed_response = extract_json(raw_response)

    required_keys = [
        "intent",
        "action_required",
        "reply",
        "action_plan",
        "required_tool",
        "confidence"
    ]

    for key in required_keys:
        if key not in parsed_response:
            parsed_response[key] = None

    if parsed_response["action_plan"] is None:
        parsed_response["action_plan"] = []

    return parsed_response