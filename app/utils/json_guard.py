import json
import re


def extract_json(blob: str):

    # try direct
    try:
        return json.loads(blob)
    except Exception:
        pass

    # try to locate {...}
    match = re.search(r"\{.*\}", blob, re.S)

    if not match:
        raise RuntimeError("LLM did not return JSON:\n" + blob)

    cleaned = match.group(0)

    # Remove control characters
    cleaned = cleaned.replace("\n", "\\n")
    cleaned = cleaned.replace("\t", " ")

    return json.loads(cleaned)
