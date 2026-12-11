from agents.base_agent import (
    BaseAgent
)

from schemas.regression import (
    RegressionSuite
)


class RegressionAgent(
    BaseAgent
):

    def __init__(
        self
    ):

        super().__init__(
            "regression.txt"
        )

    def generate(
        self,
        bug,
        knowledge
    ):

        result = self.invoke(

            bug=bug,

            knowledge=knowledge

        )

        return (

            RegressionSuite
            .model_validate(
                result
            )

        )


_agent = RegressionAgent()


def generate_regression(
    bug,
    knowledge
):

    return (

        _agent.generate(

            bug,

            knowledge

        )

    )