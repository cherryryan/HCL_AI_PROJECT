from typing import Type
from pydantic import BaseModel
from crewai.tools import BaseTool


class ApprovalInput(BaseModel):
    amount: float


class ApprovalCheckerTool(BaseTool):
    name: str = "Approval Threshold Checker"
    description: str = "Determines the approval tier."
    args_schema: Type[BaseModel] = ApprovalInput

    def _run(self, amount: float) -> dict:

        if amount <= 500:
            return {
                "tier": "AUTO_APPROVAL",
                "policy": "POL-APR-01"
            }

        if amount <= 2000:
            return {
                "tier": "MANAGER_APPROVAL",
                "policy": "POL-APR-02"
            }

        return {
            "tier": "MANUAL_REVIEW",
            "policy": "POL-APR-03"
        }