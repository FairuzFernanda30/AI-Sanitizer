import json
import os
from datetime import datetime, timezone
from typing import Dict, Any

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "audit_log.jsonl")


def write_audit_log(
    sanitized_input: str,
    entities_redacted: Dict[str, int],
    llm_output: str,
    status: str = "success",
) -> str:
    os.makedirs(LOG_DIR, exist_ok=True)

    entry: Dict[str, Any] = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sanitized_input": sanitized_input,
        "entities_redacted": entities_redacted,
        "llm_output": llm_output,
        "status": status,
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    return LOG_FILE