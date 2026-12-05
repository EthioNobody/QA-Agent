import json
from pathlib import Path


class Repository:

    @staticmethod
    def load_bugs():

        bugs = []

        for file in Path(
            "knowledge/bugs"
        ).glob("*.json"):

            with open(
                file,
                encoding="utf-8"
            ) as f:

                bugs.append(
                    json.load(f)
                )

        return bugs

    @staticmethod
    def load_test_suites():

        suites = []

        for file in Path(
            "knowledge/testcases"
        ).glob("*.json"):

            with open(
                file,
                encoding="utf-8"
            ) as f:

                suites.append(
                    json.load(f)
                )

        return suites