from uuid import uuid4

from agents.base_agent import (
    BaseAgent
)

from schemas.bug import (
    BugReport
)


class BugAgent(
    BaseAgent
):

    def __init__(
        self
    ):

        super().__init__(
            "bug.txt"
        )

    def create(
        self,
        bug_data: str
    ):

        result = self.invoke(
            bug_data=bug_data
        )

        #
        # Defensive ID generation
        #

        if not result.get(
            "bug_id"
        ):

            result["bug_id"] = (

                f"BUG-"

                f"{uuid4().hex[:8].upper()}"

            )

        return (

            BugReport
            .model_validate(
                result
            )

        )


_agent = BugAgent()


def create_bug(
    bug_data
):

    return _agent.create(
        bug_data
    )