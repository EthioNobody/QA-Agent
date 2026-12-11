from pathlib import Path


PROMPTS_DIR = Path(
    "prompts"
)


def load_prompt(
    filename: str
):

    path = (
        PROMPTS_DIR
        / filename
    )

    return path.read_text(
        encoding="utf-8"
    )


def load_qa_rules():

    path = (

        PROMPTS_DIR

        / "qa_rules.txt"

    )

    return path.read_text(
        encoding="utf-8"
    )