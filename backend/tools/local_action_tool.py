import os
import platform
import subprocess
import webbrowser
from pathlib import Path


SYSTEM_NAME = platform.system()


SAFE_APP_ALIASES = {
    "chrome": "Google Chrome",
    "google chrome": "Google Chrome",
    "safari": "Safari",
    "firefox": "Firefox",
    "vscode": "Visual Studio Code",
    "vs code": "Visual Studio Code",
    "visual studio code": "Visual Studio Code",
    "terminal": "Terminal",
    "finder": "Finder",
    "notes": "Notes",
    "calculator": "Calculator",
    "calendar": "Calendar",
    "music": "Music",
    "spotify": "Spotify",
    "whatsapp": "WhatsApp",
    "telegram": "Telegram",
    "discord": "Discord",
}


COMMON_WEBSITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "linkedin": "https://www.linkedin.com",
    "instagram": "https://www.instagram.com",
    "twitter": "https://x.com",
    "x": "https://x.com",
    "reddit": "https://www.reddit.com",
    "stackoverflow": "https://stackoverflow.com",
}


SAFE_FILE_EXTENSIONS = {
    ".txt",
    ".md",
    ".py",
    ".js",
    ".jsx",
    ".html",
    ".css",
    ".json",
    ".csv",
    ".log",
}


RISKY_ACTION_KEYWORDS = [
    "delete",
    "remove",
    "erase",
    "wipe",
    "clear",
    "format",
    "rename",
    "move",
    "edit",
    "modify",
    "overwrite",
    "run command",
    "execute command",
    "terminal command",
    "shell command",
    "shutdown",
    "restart",
    "reboot",
    "sleep",
    "lock",
    "logout",
    "log out",
    "install",
    "uninstall",
    "system settings",
    "change settings",
    "send email",
    "send message",
    "send whatsapp",
    "send sms",
]


def get_desktop_path():
    return Path.home() / "Desktop"


def get_downloads_path():
    return Path.home() / "Downloads"


def get_documents_path():
    return Path.home() / "Documents"


def normalize_text(text: str):
    return text.lower().strip()


def get_base_path(location: str = "desktop"):
    normalized_location = normalize_text(location)

    if normalized_location in ["desktop", "my desktop"]:
        return get_desktop_path()

    if normalized_location in ["downloads", "download"]:
        return get_downloads_path()

    if normalized_location in ["documents", "document"]:
        return get_documents_path()

    return get_desktop_path()


def sanitize_name(name: str):
    return name.strip().replace("/", "-").replace("\\", "-")


def open_website(url_or_name: str):
    """
    Opens a website in the default browser.
    """

    target = normalize_text(url_or_name)

    if target in COMMON_WEBSITES:
        url = COMMON_WEBSITES[target]
    elif target.startswith("http://") or target.startswith("https://"):
        url = target
    elif "." in target:
        url = f"https://{target}"
    else:
        url = f"https://www.google.com/search?q={target.replace(' ', '+')}"

    webbrowser.open(url)

    return {
        "success": True,
        "message": f"Opened website: {url}",
        "data": {
            "url": url
        }
    }


def open_application(app_name: str):
    """
    Opens an application safely.
    """

    normalized_name = normalize_text(app_name)
    app_to_open = SAFE_APP_ALIASES.get(normalized_name, app_name)

    try:
        if SYSTEM_NAME == "Darwin":
            subprocess.run(["open", "-a", app_to_open], check=True)

        elif SYSTEM_NAME == "Windows":
            subprocess.Popen(app_to_open, shell=True)

        elif SYSTEM_NAME == "Linux":
            subprocess.Popen([normalized_name])

        else:
            return {
                "success": False,
                "message": f"Unsupported operating system: {SYSTEM_NAME}",
                "data": {}
            }

        return {
            "success": True,
            "message": f"Opened application: {app_to_open}",
            "data": {
                "application": app_to_open
            }
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Could not open application '{app_to_open}': {str(error)}",
            "data": {
                "application": app_to_open
            }
        }


def open_folder(folder_name_or_path: str):
    """
    Opens a folder using the system file explorer.
    """

    target = normalize_text(folder_name_or_path)

    if target in ["desktop", "my desktop"]:
        folder_path = get_desktop_path()
    elif target in ["downloads", "download"]:
        folder_path = get_downloads_path()
    elif target in ["documents", "document"]:
        folder_path = get_documents_path()
    else:
        folder_path = Path(folder_name_or_path).expanduser()

        if not folder_path.is_absolute():
            folder_path = get_desktop_path() / folder_name_or_path

    try:
        if not folder_path.exists():
            return {
                "success": False,
                "message": f"Folder does not exist: {folder_path}",
                "data": {
                    "path": str(folder_path)
                }
            }

        if SYSTEM_NAME == "Darwin":
            subprocess.run(["open", str(folder_path)], check=True)

        elif SYSTEM_NAME == "Windows":
            os.startfile(str(folder_path))

        elif SYSTEM_NAME == "Linux":
            subprocess.run(["xdg-open", str(folder_path)], check=True)

        else:
            return {
                "success": False,
                "message": f"Unsupported operating system: {SYSTEM_NAME}",
                "data": {}
            }

        return {
            "success": True,
            "message": f"Opened folder: {folder_path}",
            "data": {
                "path": str(folder_path)
            }
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Could not open folder: {str(error)}",
            "data": {
                "path": str(folder_path)
            }
        }


def create_folder(folder_name: str, location: str = "desktop"):
    """
    Creates a folder in a safe known location.
    """

    if not folder_name or not folder_name.strip():
        return {
            "success": False,
            "message": "Folder name cannot be empty.",
            "data": {}
        }

    safe_folder_name = sanitize_name(folder_name)
    base_path = get_base_path(location)
    folder_path = base_path / safe_folder_name

    try:
        folder_path.mkdir(parents=True, exist_ok=True)

        return {
            "success": True,
            "message": f"Folder created successfully: {folder_path}",
            "data": {
                "path": str(folder_path)
            }
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Could not create folder: {str(error)}",
            "data": {
                "path": str(folder_path)
            }
        }


def create_file(file_name: str, content: str = "", location: str = "desktop"):
    """
    Creates a safe file in a safe known location.
    """

    if not file_name or not file_name.strip():
        return {
            "success": False,
            "message": "File name cannot be empty.",
            "data": {}
        }

    safe_file_name = sanitize_name(file_name)

    if "." not in safe_file_name:
        safe_file_name += ".txt"

    file_extension = Path(safe_file_name).suffix.lower()

    if file_extension not in SAFE_FILE_EXTENSIONS:
        return {
            "success": False,
            "message": (
                f"File type '{file_extension}' is not allowed yet. "
                f"Allowed types: {', '.join(sorted(SAFE_FILE_EXTENSIONS))}"
            ),
            "data": {
                "file_name": safe_file_name
            }
        }

    base_path = get_base_path(location)
    file_path = base_path / safe_file_name

    try:
        if file_path.exists():
            return {
                "success": False,
                "message": f"File already exists: {file_path}",
                "data": {
                    "path": str(file_path)
                }
            }

        file_path.write_text(content, encoding="utf-8")

        return {
            "success": True,
            "message": f"File created successfully: {file_path}",
            "data": {
                "path": str(file_path),
                "extension": file_extension
            }
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"Could not create file: {str(error)}",
            "data": {
                "path": str(file_path)
            }
        }


def extract_name_after_keywords(text: str, keywords: list):
    """
    Extracts file/folder name from a natural language command.
    """

    extracted = text

    for keyword in keywords:
        extracted = extracted.replace(keyword, "")

    extracted = (
        extracted.replace("named", "")
        .replace("called", "")
        .replace("on my desktop", "")
        .replace("on desktop", "")
        .replace("in desktop", "")
        .replace("in my desktop", "")
        .replace("inside desktop", "")
        .replace("on my downloads", "")
        .replace("in downloads", "")
        .replace("in my downloads", "")
        .replace("on my documents", "")
        .replace("in documents", "")
        .replace("in my documents", "")
        .strip()
    )

    return extracted


def detect_location(user_message: str):
    """
    Detects target location from user command.
    """

    text = normalize_text(user_message)

    if "download" in text:
        return "downloads"

    if "document" in text:
        return "documents"

    return "desktop"


def detect_risky_action(text: str):
    """
    Detects risky local action commands.
    """

    matched_keywords = []

    for keyword in RISKY_ACTION_KEYWORDS:
        if keyword in text:
            matched_keywords.append(keyword)

    if not matched_keywords:
        return None

    return {
        "action": "risky_operation",
        "target": None,
        "requires_confirmation": True,
        "matched_keywords": matched_keywords
    }


def detect_local_action(user_message: str):
    """
    Rule-based detector for local laptop actions.
    """

    text = normalize_text(user_message)

    risky_action = detect_risky_action(text)

    if risky_action:
        return risky_action

    if "open youtube" in text:
        return {
            "action": "open_website",
            "target": "youtube"
        }

    if "open google" in text:
        return {
            "action": "open_website",
            "target": "google"
        }

    if "open github" in text:
        return {
            "action": "open_website",
            "target": "github"
        }

    if "open gmail" in text:
        return {
            "action": "open_website",
            "target": "gmail"
        }

    if "open chatgpt" in text:
        return {
            "action": "open_website",
            "target": "chatgpt"
        }

    if "open linkedin" in text:
        return {
            "action": "open_website",
            "target": "linkedin"
        }

    if "open instagram" in text:
        return {
            "action": "open_website",
            "target": "instagram"
        }

    if "open reddit" in text:
        return {
            "action": "open_website",
            "target": "reddit"
        }

    if "open stackoverflow" in text or "open stack overflow" in text:
        return {
            "action": "open_website",
            "target": "stackoverflow"
        }

    if text.startswith("open "):
        target = text.replace("open ", "", 1).strip()

        if target in COMMON_WEBSITES or "." in target:
            return {
                "action": "open_website",
                "target": target
            }

        if target in SAFE_APP_ALIASES:
            return {
                "action": "open_application",
                "target": target
            }

        if target in ["desktop", "downloads", "download", "documents", "document"]:
            return {
                "action": "open_folder",
                "target": target
            }

        return {
            "action": "open_application",
            "target": target
        }

    if "create folder" in text or "make folder" in text:
        folder_name = extract_name_after_keywords(
            text,
            ["create folder", "make folder"]
        )

        if not folder_name:
            folder_name = "New A.S.T.R.A Folder"

        return {
            "action": "create_folder",
            "target": folder_name,
            "location": detect_location(user_message)
        }

    if "create file" in text or "make file" in text:
        file_name = extract_name_after_keywords(
            text,
            ["create file", "make file"]
        )

        if not file_name:
            file_name = "astra_note.txt"

        return {
            "action": "create_file",
            "target": file_name,
            "content": "",
            "location": detect_location(user_message)
        }

    if "create txt" in text or "make txt" in text:
        file_name = extract_name_after_keywords(
            text,
            ["create txt", "make txt"]
        )

        if not file_name:
            file_name = "astra_note.txt"

        if not file_name.endswith(".txt"):
            file_name += ".txt"

        return {
            "action": "create_file",
            "target": file_name,
            "content": "",
            "location": detect_location(user_message)
        }

    return {
        "action": "unsupported",
        "target": None
    }


def execute_local_action(action_details: dict):
    """
    Executes safe local actions only.
    Risky actions are blocked from direct execution.
    """

    action = action_details.get("action")
    target = action_details.get("target")

    if action == "risky_operation":
        return {
            "success": False,
            "message": (
                "This action is considered risky and cannot be executed directly. "
                "It must go through the safety permission layer first."
            ),
            "data": {
                "action": action,
                "target": target,
                "requires_confirmation": True,
                "matched_keywords": action_details.get("matched_keywords", [])
            }
        }

    if action == "open_website":
        return open_website(target)

    if action == "open_application":
        return open_application(target)

    if action == "open_folder":
        return open_folder(target)

    if action == "create_folder":
        return create_folder(
            folder_name=target,
            location=action_details.get("location", "desktop")
        )

    if action == "create_file":
        return create_file(
            file_name=target,
            content=action_details.get("content", ""),
            location=action_details.get("location", "desktop")
        )

    return {
        "success": False,
        "message": "This local action is not supported yet.",
        "data": {
            "action": action,
            "target": target
        }
    }


def handle_local_laptop_action(user_message: str, action_plan: list):
    """
    Handles safe local laptop actions.
    """

    action_details = detect_local_action(user_message)
    execution = execute_local_action(action_details)

    return {
        "module": "local_action_tool",
        "executed": execution.get("success", False),
        "status": "completed" if execution.get("success") else "failed",
        "message": execution.get("message"),
        "detected_action": action_details,
        "steps_received": len(action_plan),
        "results": [
            execution
        ]
    }