import json
from datetime import datetime
from typing import Any, Dict

def write_json_report(module_name: str, payload: Dict[str, Any]) -> str:
    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    filename = f"report_{module_name}_{ts}.json"
    report = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "module": module_name,
        "payload": payload
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    return filename
