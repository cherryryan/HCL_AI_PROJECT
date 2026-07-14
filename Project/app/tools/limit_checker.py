from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool


class LimitInput(BaseModel):
    category: str = Field(...)
    amount: float = Field(...)
    days: int = Field(default=1)
    nights: int = Field(default=1)


class LimitCheckerTool(BaseTool):
    name: str = "Limit Checker"
    description: str = "Checks reimbursement limits."

    args_schema: Type[BaseModel] = LimitInput

    def _run(
        self,
        category: str,
        amount: float,
        days: int = 1,
        nights: int = 1,
    ) -> dict:

        approved = amount
        deducted = 0
        refs = []

        if category == "meals":
            limit = 75 * days
            approved = min(amount, limit)
            deducted = max(0, amount - limit)
            refs.append("POL-PD-01")

        elif category == "lodging":
            limit = 200 * nights
            approved = min(amount, limit)
            deducted = max(0, amount - limit)
            refs.append("POL-PD-02")

        elif category == "ground_transport":
            limit = 50 * days
            approved = min(amount, limit)
            deducted = max(0, amount - limit)
            refs.append("POL-PD-03")

        return {
            "approved": approved,
            "deducted": deducted,
            "policy_refs": refs,
        }