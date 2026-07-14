from typing import Type

from pydantic import BaseModel
from crewai.tools import BaseTool


class ValidatorInput(BaseModel):
    result: dict


class OutputValidatorTool(BaseTool):
    name: str = "Output Validator Tool"
    description: str = "..."
    args_schema: Type[BaseModel] = ValidatorInput

    def _run(self, result: dict) -> dict:

        required = [
            "claim_id",
            "decision",
            "approved_amount",
            "deducted_amount",
            "missing_docs",
            "policy_refs",
            "confidence",
            "explanation",
            "tools_used",
        ]

        missing = [field for field in required if field not in result]

        return {
            "valid": len(missing) == 0,
            "missing_fields": missing,
        }