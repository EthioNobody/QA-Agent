from agents.base_agent import BaseAgent
from schemas.requirement import RequirementAnalysis
from services.report_service import timestamp


class RequirementAgent(
    BaseAgent
):

    prompt_file = (
        "prompts/requirement.txt"
    )


def analyze(
    requirement: str
):

    agent = RequirementAgent()

    result = agent.invoke(
        requirement=requirement
    )

    return RequirementAnalysis.model_validate(
        result
    )
    
