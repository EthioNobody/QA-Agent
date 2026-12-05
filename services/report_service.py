import json
from pathlib import Path
from datetime import datetime


def save_json(data, path):

    Path(path).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=2
        )


def timestamp():

    return datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )