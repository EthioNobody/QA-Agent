from services.repository_service import (
    Repository
)

from schemas.knowledge import (
    KnowledgeArtifact
)

from services.taxonomy_service import (
    TaxonomyService
)

from services.repository_service import (
    Repository
)


class KnowledgeRetriever:

    @staticmethod
    def get_full_knowledge():

        return (

            Repository
            .load_all_artifacts()

        )

    @staticmethod
    def retrieve_artifact(
        artifact_id: str
    ):

        #
        # BUGS
        #

        bug = (
            Repository.get_bug_by_id(
                artifact_id
            )
        )

        if bug:

            return KnowledgeArtifact(

                artifact_id=
                bug.get(
                    "bug_id",
                    artifact_id
                ),

                artifact_type=
                "Bug",

                module=
                bug.get(
                    "module"
                ),

                bug_type=
                bug.get(
                    "bug_type"
                ),

                root_causes=
                bug.get(
                    "root_cause_hypothesis",
                    []
                ),

                risk_areas=
                bug.get(
                    "affected_areas",
                    []
                ),

                related_patterns=[],

                content=
                bug.get(
                    "summary",
                    ""
                )

            )

        #
        # REGRESSIONS
        #

        regressions = (
            Repository.load_regressions()
        )

        for regression in regressions:

            if (

                regression.get(
                    "regression_id"
                )

                ==

                artifact_id

            ):

                return KnowledgeArtifact(

                    artifact_id=
                    artifact_id,

                    artifact_type=
                    "Regression",

                    module=None,

                    bug_type=None,

                    root_causes=[],

                    risk_areas=
                    regression.get(
                        "risk_areas",
                        []
                    ),

                    related_patterns=
                    regression.get(
                        "related_bug_patterns",
                        []
                    ),

                    content=str(
                        regression
                    )

                )

        #
        # TEST SUITES
        #

        suites = (
            Repository.load_testcases()
        )

        for suite in suites:

            if (

                suite.get(
                    "suite_id"
                )

                ==

                artifact_id

            ):

                return KnowledgeArtifact(

                    artifact_id=
                    artifact_id,

                    artifact_type=
                    "TestSuite",

                    module=
                    suite.get(
                        "feature_name"
                    ),

                    bug_type=None,

                    root_causes=[],

                    risk_areas=[],

                    related_patterns=[],

                    content=str(
                        suite
                    )

                )

        return None

    @staticmethod
    def retrieve_artifacts(
        artifact_ids
    ):

        results = []

        for artifact_id in artifact_ids:

            artifact = (

                KnowledgeRetriever
                .retrieve_artifact(
                    artifact_id
                )

            )

            if artifact:

                results.append(
                    artifact
                )

        return results

    @staticmethod
    def summarize_knowledge(
        artifacts
    ):

        root_causes = set()

        risk_areas = set()

        modules = set()

        bug_types = set()

        patterns = set()

        for artifact in artifacts:

            modules.update(

                filter(
                    None,
                    [artifact.module]
                )

            )

            bug_types.update(

                filter(
                    None,
                    [artifact.bug_type]
                )

            )

            root_causes.update(
                artifact.root_causes
            )

            classified = (

                TaxonomyService
                .split_areas(
                    artifact.risk_areas
                )

            )

            modules.update(
                classified[
                    "modules"
                ]
            )

            risk_areas.update(
                classified[
                    "risks"
                ]
            )

            patterns.update(
                artifact.related_patterns
            )

        return {

            "modules":
                sorted(
                    modules
                ),

            "bug_types":
                sorted(
                    bug_types
                ),

            "root_causes":
                sorted(
                    root_causes
                ),

            "risk_areas":
                sorted(
                    risk_areas
                ),

            "patterns":
                sorted(
                    patterns
                )

        }