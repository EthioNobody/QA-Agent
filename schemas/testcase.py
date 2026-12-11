from pydantic import (
    BaseModel,
    Field
)

from typing import (
    List,
    Literal
)

import uuid


#
# Canonical Test Types
#

TestType = Literal[
    "Positive",
    "Negative",
    "Boundary",
    "Security",
    "Accessibility",
    "Hierarchy",
    "Concurrency",
    "Data Persistence",
    "Data Integrity",
    "Business Rule",
    "API",
    "Regression"
]


#
# Canonical Priorities
#

PriorityType = Literal[
    "Low",
    "Medium",
    "High",
    "Critical"
]


#
# Individual Test Case
#

class TestCase(
    BaseModel
):

    id: str

    title: str

    type: TestType

    priority: PriorityType

    description: str

    preconditions: List[str] = Field(
        default_factory=list
    )

    steps: List[str] = Field(
        default_factory=list
    )

    expected_results: List[str] = Field(
        default_factory=list
    )


#
# Test Suite
#

class TestSuite(
    BaseModel
):

    suite_id: str = Field(

        default_factory=lambda:

        f"TS-{uuid.uuid4().hex[:8].upper()}"

    )

    feature_name: str

    test_cases: List[TestCase] = Field(
        default_factory=list
    )


#
# Search Result View
#

class TestSuiteSummary(
    BaseModel
):

    suite_id: str

    feature_name: str

    total_tests: int

    positive_tests: int = 0

    negative_tests: int = 0

    boundary_tests: int = 0

    security_tests: int = 0

    accessibility_tests: int = 0

    hierarchy_tests: int = 0

    concurrency_tests: int = 0

    data_integrity_tests: int = 0

    api_tests: int = 0

    regression_tests: int = 0