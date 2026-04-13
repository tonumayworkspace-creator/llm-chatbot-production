import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("logs.json")


def log_interaction(session_id: str, user_input: str, response: str):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "session_id": session_id,
        "user_input": user_input,
        "response": response
    }

    # Ensure file exists
    if not LOG_FILE.exists():
        LOG_FILE.touch()

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")