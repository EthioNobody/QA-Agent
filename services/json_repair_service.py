import re


def repair_json(
    text: str
) -> str:

    text = re.sub(
        r'\{\s*"\s*"id"',
        '{"id"',
        text
    )

    text = re.sub(
        r'"\s*\n\s*"id"',
        '"id"',
        text
    )

    text = re.sub(
        r'\n\s*"\s*\n\s*"id"',
        '\n"id"',
        text
    )

    text = text.replace(
        "\t",
        " "
    )

    return text