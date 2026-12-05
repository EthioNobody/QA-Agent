from uuid import uuid4

from agents.base_agent import BaseAgent
from schemas.bug import BugReport


class BugAgent(BaseAgent):

    prompt_file = (
        "prompts/bug.txt"
    )


def create_bug(
    issue
) -> BugReport:

    agent = BugAgent()

    result = agent.invoke(
        issue=issue
    )

    bug = BugReport.model_validate(
        result
    )

    bug.bug_id = (
        f"BUG-{uuid4().hex[:8].upper()}"
    )

    return bug