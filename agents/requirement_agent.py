from agents.base_agent import (
    BaseAgent
)

from schemas.requirement import (
    RequirementAnalysis
)


class RequirementAgent(
    BaseAgent
):

    def __init__(
        self
    ):

        super().__init__(
            "requirement.txt"
        )

    def analyze(
        self,
        requirement: str
    ):

        result = self.invoke(
            requirement=requirement
        )

        return (

            RequirementAnalysis
            .model_validate(
                result
            )

        )


_agent = RequirementAgent()


def analyze(
    requirement: str
):

    return (
        _agent.analyze(
            requirement
        )
    )