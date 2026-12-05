from uuid import uuid4

from agents.base_agent import BaseAgent
from schemas.testcase import TestSuite


class TestCaseAgent(BaseAgent):

    prompt_file = "prompts/testcase.txt"


def generate(analysis) -> TestSuite:

    agent = TestCaseAgent()

    result = agent.invoke(
        analysis=analysis
    )

    # Normalize AI output before validation
    for test_case in result.get("test_cases", []):

        if "type" in test_case:

            test_case["type"] = (
                test_case["type"]
                .replace("_", " ")
                .title()
            )

        if "priority" in test_case:

            test_case["priority"] = (
                test_case["priority"]
                .title()
            )

    suite = TestSuite.model_validate(
        result
    )

    suite.suite_id = (
        f"TS-{uuid4().hex[:8].upper()}"
    )

    return suite