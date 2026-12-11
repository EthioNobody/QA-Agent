from uuid import uuid4

from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List,
    Literal
)


SeverityType = Literal[
    "Low",
    "Medium",
    "High",
    "Critical"
]


PriorityType = Literal[
    "Low",
    "Medium",
    "High",
    "Critical"
]


class BugReport(
    BaseModel
):

    bug_id: str = Field(

        default_factory=lambda:

        f"BUG-{uuid4().hex[:8].upper()}"

    )

    bug_type: str

    title: str

    module: str

    severity: SeverityType

    priority: PriorityType

    summary: str

    preconditions: List[str] = Field(
        default_factory=list
    )

    steps_to_reproduce: List[str] = Field(
        default_factory=list
    )

    expected_result: str

    actual_result: str

    root_cause_hypothesis: List[str] = Field(
        default_factory=list
    )

    affected_areas: List[str] = Field(
        default_factory=list
    )