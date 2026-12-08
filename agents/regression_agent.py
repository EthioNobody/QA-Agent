from uuid import uuid4

from agents.base_agent import BaseAgent

from schemas.regression import (
    RegressionSuite
)


class RegressionAgent(
    BaseAgent
):

    prompt_file = (
        "prompts/regression.txt"
    )


def generate_regression(
    bug,
    knowledge
) -> RegressionSuite:

    agent = RegressionAgent()

    result = agent.invoke(

        bug=bug,

        knowledge=knowledge

    )

    suite = RegressionSuite.model_validate(
        result
    )

    suite.regression_id = (
        f"REG-{uuid4().hex[:8].upper()}"
    )

    return suite