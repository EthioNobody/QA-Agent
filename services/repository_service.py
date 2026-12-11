from pathlib import Path
import json


class Repository:

    # ==================================================
    # CORE LOADERS
    # ==================================================

    @staticmethod
    def load_directory(
        directory: str
    ):

        path = Path(directory)

        if not path.exists():

            return []

        records = []

        for file in path.glob(
            "*.json"
        ):

            try:

                with open(
                    file,
                    encoding="utf-8"
                ) as f:

                    records.append(
                        json.load(f)
                    )

            except Exception as exc:

                print(
                    f"Failed loading: {file}"
                )

                print(exc)

        return records

    @staticmethod
    def _load_directory(
        directory: str
    ):

        return Repository.load_directory(
            directory
        )

    # ==================================================
    # KNOWLEDGE STORES
    # ==================================================

    @staticmethod
    def load_requirements():

        return Repository.load_directory(
            "knowledge/requirements"
        )

    @staticmethod
    def load_testcases():

        return Repository.load_directory(
            "knowledge/testcases"
        )

    @staticmethod
    def load_bugs():

        return Repository.load_directory(
            "knowledge/bugs"
        )

    @staticmethod
    def load_regressions():

        return Repository.load_directory(
            "knowledge/regressions"
        )

    @staticmethod
    def load_releases():

        return Repository.load_directory(
            "knowledge/releases"
        )

    # ==================================================
    # AGGREGATION
    # ==================================================

    @staticmethod
    def load_all_artifacts():

        return {

            "requirements":
                Repository.load_requirements(),

            "testcases":
                Repository.load_testcases(),

            "bugs":
                Repository.load_bugs(),

            "regressions":
                Repository.load_regressions(),

            "releases":
                Repository.load_releases()

        }

    @staticmethod
    def all_artifacts_flat():

        items = []

        collections = {

            "Requirement":
                Repository.load_requirements(),

            "TestSuite":
                Repository.load_testcases(),

            "Bug":
                Repository.load_bugs(),

            "Regression":
                Repository.load_regressions()

        }

        for artifact_type, records in collections.items():

            for record in records:

                items.append(

                    {
                        "artifact_type":
                            artifact_type,

                        "data":
                            record
                    }

                )

        return items

    # ==================================================
    # SEARCH
    # ==================================================

    @staticmethod
    def search_all(
        query: str
    ):

        if not query:

            return []

        query = query.lower()

        matches = []

        for artifact in (
            Repository.all_artifacts_flat()
        ):

            text = str(
                artifact["data"]
            ).lower()

            if query in text:

                matches.append(
                    artifact
                )

        return matches

    # ==================================================
    # BUG LOOKUPS
    # ==================================================

    @staticmethod
    def get_bug_by_id(
        bug_id: str
    ):

        for bug in (
            Repository.load_bugs()
        ):

            if (

                bug.get(
                    "bug_id"
                )

                ==

                bug_id

            ):

                return bug

        return None

    # ==================================================
    # TESTSUITE LOOKUPS
    # ==================================================

    @staticmethod
    def get_test_suite_by_id(
        suite_id: str
    ):

        for suite in (
            Repository.load_testcases()
        ):

            if (

                suite.get(
                    "suite_id"
                )

                ==

                suite_id

            ):

                return suite

        return None

    # ==================================================
    # REGRESSION LOOKUPS
    # ==================================================

    @staticmethod
    def get_regression_by_id(
        regression_id: str
    ):

        for regression in (
            Repository.load_regressions()
        ):

            if (

                regression.get(
                    "regression_id"
                )

                ==

                regression_id

            ):

                return regression

        return None

    # ==================================================
    # GENERIC LOOKUP
    # ==================================================

    @staticmethod
    def get_artifact(
        artifact_id: str
    ):

        artifact = (

            Repository
            .get_bug_by_id(
                artifact_id
            )

        )

        if artifact:

            return {

                "artifact_type":
                    "Bug",

                "data":
                    artifact
            }

        artifact = (

            Repository
            .get_test_suite_by_id(
                artifact_id
            )

        )

        if artifact:

            return {

                "artifact_type":
                    "TestSuite",

                "data":
                    artifact
            }

        artifact = (

            Repository
            .get_regression_by_id(
                artifact_id
            )

        )

        if artifact:

            return {

                "artifact_type":
                    "Regression",

                "data":
                    artifact
            }

        return None

    # ==================================================
    # TITLES
    # ==================================================

    @staticmethod
    def get_artifact_title(
        item: dict
    ):

        return (

            item.get(
                "title"
            )

            or

            item.get(
                "feature_name"
            )

            or

            item.get(
                "bug_id"
            )

            or

            item.get(
                "suite_id"
            )

            or

            item.get(
                "regression_id"
            )

            or

            "Unknown"

        )

    # ==================================================
    # HEALTH
    # ==================================================

    @staticmethod
    def repository_health():

        return {

            "requirements":
                len(
                    Repository
                    .load_requirements()
                ),

            "testcases":
                len(
                    Repository
                    .load_testcases()
                ),

            "bugs":
                len(
                    Repository
                    .load_bugs()
                ),

            "regressions":
                len(
                    Repository
                    .load_regressions()
                ),

            "releases":
                len(
                    Repository
                    .load_releases()
                )

        }

    @staticmethod
    def repository_stats():

        return (
            Repository
            .repository_health()
        )