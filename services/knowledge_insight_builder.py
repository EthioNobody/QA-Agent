from schemas.knowledge import (

    KnowledgeInsight,

    SimilarBug

)

from services.taxonomy_service import (
    TaxonomyService
)


class KnowledgeInsightBuilder:

    @staticmethod
    def build(

        bugs,

        regressions,

        test_suites

    ):

        root_causes = set()

        modules = set()

        risk_areas = set()

        patterns = set()

        regression_ids = set()

        suite_ids = set()

        similar_bugs = []

        representative_bug = ""

        for bug in bugs:

            bug_id = str(

                bug.get(
                    "bug_id"
                )

                or

                "UNKNOWN"

            )

            if not representative_bug:

                representative_bug = (
                    bug_id
                )

            similar_bugs.append(

                SimilarBug(

                    bug_id=bug_id,

                    bug_type=str(

                        bug.get(
                            "bug_type"
                        )

                        or
                        ""

                    ),

                    title=str(

                        bug.get(
                            "title"
                        )

                        or
                        ""

                    ),

                    module=str(

                        bug.get(
                            "module"
                        )

                        or
                        ""

                    ),

                    severity=str(

                        bug.get(
                            "severity"
                        )

                        or
                        ""

                    ),

                    priority=str(

                        bug.get(
                            "priority"
                        )

                        or
                        ""

                    )

                )

            )

            for cause in (

                bug.get(
                    "root_cause_hypothesis",
                    []
                )

            ):

                root_causes.add(

                    TaxonomyService
                    .normalize(
                        cause
                    )

                )

            module = (

                bug.get(
                    "module"
                )

            )

            if module:

                modules.add(

                    TaxonomyService
                    .normalize(
                        module
                    )

                )

            for area in (

                bug.get(
                    "affected_areas",
                    []
                )

            ):

                risk_areas.add(

                    TaxonomyService
                    .normalize(
                        area
                    )

                )

        #
        # Regressions
        #

        for regression in regressions:

            regression_id = (

                regression.get(
                    "regression_id"
                )

            )

            if regression_id:

                regression_ids.add(
                    regression_id
                )

            for pattern in (

                regression.get(
                    "related_bug_patterns",
                    []
                )

            ):
                pattern = (

                TaxonomyService
                .normalize_pattern(
                    pattern
                )

            )

            #
            # Ignore noisy ids
            #

            if pattern.startswith(
                "BUG-"
            ):

                continue

            patterns.add(
                pattern
            )
        #
        # Test Suites
        #

        for suite in test_suites:

            suite_id = (

                suite.get(
                    "suite_id"
                )

            )

            if suite_id:

                suite_ids.add(
                    suite_id
                )

        #
        # Focus Areas
        #

        recommended_focus = sorted(

            risk_areas

        )[:10]

        return KnowledgeInsight(

            occurrence_count=
            len(
                bugs
            ),

            representative_bug=
            representative_bug,

            similar_bugs=
            similar_bugs,

            recurring_patterns=
            sorted(
                patterns
            ),

            recommended_focus_areas=
            recommended_focus,

            root_causes=
            sorted(
                root_causes
            ),

            affected_modules=
            sorted(
                modules
            ),

            risk_areas=
            sorted(
                risk_areas
            ),

            regressions=
            sorted(
                regression_ids
            ),

            test_suites=
            sorted(
                suite_ids
            )

        )