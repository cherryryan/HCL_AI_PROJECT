from typing import List, Type

from pydantic import BaseModel
from crewai.tools import BaseTool


class ReceiptItem(BaseModel):
    category: str
    amount: float
    receipt: bool


class ReceiptInput(BaseModel):
    items: List[ReceiptItem]


class ReceiptCheckerTool(BaseTool):

    name: str = "Receipt Checker"

    description: str = (
        "Checks whether required receipts are attached."
    )

    args_schema: Type[BaseModel] = ReceiptInput

    def _run(self, items):

        missing = []

        for item in items:

            if (
                item["amount"] > 25
                or item["category"] in ["airfare", "lodging"]
            ):

                if not item["receipt"]:

                    missing.append(item["category"])

        return {

            "status": len(missing) == 0,

            "missing_receipts": missing,

            "policy": "POL-RCT-01"
        }