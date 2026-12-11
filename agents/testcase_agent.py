from agents.base_agent import (
    BaseAgent
)

from schemas.testcase import (
    TestSuite
)

from services.taxonomy_service import (
    TaxonomyService
)

print(
    "LOADED NEW TESTCASE AGENT"
)

class TestCaseAgent(
    BaseAgent
):

    def __init__(
        self
    ):

        super().__init__(
            "testcase.txt"
        )

    def generate(
        self,
        analysis
    ):

        result = self.invoke(
            analysis=analysis
        )

        for case in result.get(
            "test_cases",
            []
        ):

            case["type"] = (

                TaxonomyService
                .normalize_test_type(

                    case.get(
                        "type",
                        ""
                    )

                )

            )

            case["priority"] = (

                TaxonomyService
                .normalize_priority(

                    case.get(
                        "priority",
                        ""
                    )

                )

            )

            case.setdefault(
                "preconditions",
                []
            )

            case.setdefault(
                "steps",
                []
            )

            case.setdefault(
                "expected_results",
                []
            )

        return (

            TestSuite
            .model_validate(
                result
            )

        )


_agent = TestCaseAgent()


def generate(
    analysis
):

    return (
        _agent.generate(
            analysis
        )
    )
    
