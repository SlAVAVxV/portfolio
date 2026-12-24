import json
import re


def extract_reply(raw: str) -> tuple[str, str]:
    """Извлечение reply и emotion из JSON-ответа с fallback на регулярные выражения."""
    try:
        data = json.loads(raw)
        return data.get("reply", "Sorry..."), data.get("emotion", "neutral")
    except Exception:
        m = re.search(r'"reply"\s*:\s*"([^"]+)"', raw)
        if m:
            return m.group(1), "neutral"
        return "Voice error.", "neutral"
