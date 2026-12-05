from pathlib import Path


def load_prompt(path: str) -> str:
    return Path(path).read_text(
        encoding="utf-8"
    )


def load_qa_rules() -> str:
    return Path(
        "prompts/qa_rules.txt"
    ).read_text(
        encoding="utf-8"
    )