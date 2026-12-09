from pydantic import BaseModel
from typing import Dict


class TrendResponse(
    BaseModel
):

    most_common_bug_type: str

    most_common_module: str

    most_common_root_cause: str

    most_common_risk_area: str

    total_bugs: int

    total_regressions: int

    regression_coverage_percent: float

    bug_type_distribution: Dict[
        str,
        int
    ]

    module_distribution: Dict[
        str,
        int
    ]

    summary: str