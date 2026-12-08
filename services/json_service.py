import json
import re

from services.json_repair_service import (
    repair_json
)


def extract_json(
    text: str
):

    match = re.search(
        r"\{.*\}",
        text,
        re.DOTALL
    )

    if not match:

        raise ValueError(
            "No JSON found in response."
        )

    json_text = match.group()

    json_text = repair_json(
        json_text
    )

    try:

        return json.loads(
            json_text
        )

    except json.JSONDecodeError:

        print(
            "\n=== INVALID JSON ===\n"
        )

        print(
            json_text
        )

        print(
            "\n===================\n"
        )

        raise