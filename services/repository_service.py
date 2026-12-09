import json
from pathlib import Path


class Repository:

    @staticmethod
    def _load_folder(folder):

        results = []

        path = Path(folder)

        if not path.exists():
            return results

        for file in path.glob("*.json"):

            try:

                with open(
                    file,
                    encoding="utf-8"
                ) as f:

                    results.append(
                        json.load(f)
                    )

            except Exception as e:

                print(
                    f"Failed to load {file}: {e}"
                )

        return results

    # =========================
    # LOADERS
    # =========================

    @staticmethod
    def load_bugs():

        return Repository._load_folder(
            "knowledge/bugs"
        )

    @staticmethod
    def load_testcases():

        return Repository._load_folder(
            "knowledge/testcases"
        )

    @staticmethod
    def load_regressions():

        return Repository._load_folder(
            "knowledge/regressions"
        )

    # =========================
    # LOOKUPS
    # =========================

    @staticmethod
    def get_bug_by_id(
        bug_id: str
    ):

        for bug in Repository.load_bugs():

            if (
                bug.get(
                    "bug_id"
                )
                == bug_id
            ):

                return bug

        return None

    # =========================
    # BUG FILTERS
    # =========================

    @staticmethod
    def find_bugs_by_type(
        bug_type: str
    ):

        return [

            bug

            for bug in Repository.load_bugs()

            if bug.get(
                "bug_type",
                ""
            ).lower()

            == bug_type.lower()

        ]

    @staticmethod
    def find_bugs_by_module(
        module: str
    ):

        return [

            bug

            for bug in Repository.load_bugs()

            if module.lower()

            in bug.get(
                "module",
                ""
            ).lower()

        ]

    # =========================
    # KNOWLEDGE RETRIEVAL
    # =========================

    @staticmethod
    def get_related_bugs(
        bug
    ):

        current_bug_id = bug.get(
            "bug_id"
        )

        bug_type = bug.get(
            "bug_type",
            ""
        )

        module = bug.get(
            "module",
            ""
        )

        results = []

        results.extend(
            Repository.find_bugs_by_type(
                bug_type
            )
        )

        results.extend(
            Repository.find_bugs_by_module(
                module
            )
        )

        unique = {}

        for item in results:

            bug_id = item.get(
                "bug_id"
            )

            if not bug_id:
                continue

            if (
                bug_id
                == current_bug_id
            ):
                continue

            dedupe_key = (

                item.get(
                    "title",
                    ""
                ).lower(),

                item.get(
                    "bug_type",
                    ""
                ).lower()

            )

            if (
                dedupe_key
                not in unique
            ):

                unique[
                    dedupe_key
                ] = item

        return list(
            unique.values()
        )

    # =========================
    # SEARCH
    # =========================

    @staticmethod
    def search_bugs(
        query: str
    ):

        query = query.lower()

        matches = []

        for bug in Repository.load_bugs():

            searchable = str(
                bug
            ).lower()

            if query in searchable:

                matches.append(
                    bug
                )

        return matches

    @staticmethod
    def search_testcases(
        query: str
    ):

        query = query.lower()

        matches = []

        for suite in Repository.load_testcases():

            searchable = str(
                suite
            ).lower()

            if query in searchable:

                matches.append(
                    suite
                )

        return matches

    @staticmethod
    def search_regressions(
        query: str
    ):

        query = query.lower()

        matches = []

        for regression in Repository.load_regressions():

            searchable = str(
                regression
            ).lower()

            if query in searchable:

                matches.append(
                    regression
                )

        return matches

    @staticmethod
    def search_all(
        query: str
    ):

        return {

            "bugs":
                Repository.search_bugs(
                    query
                ),

            "testcases":
                Repository.search_testcases(
                    query
                ),

            "regressions":
                Repository.search_regressions(
                    query
                )

        }
