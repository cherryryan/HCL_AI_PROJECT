from typing import List

from pydantic import BaseModel


class ClaimItem(BaseModel):

    category: str

    description: str

    amount: float

    receipt: bool


class ClaimRequest(BaseModel):

    claim_id: str

    employee: str

    trip_start: str

    trip_end: str

    submitted: str

    items: List[ClaimItem]


class ClaimResult(BaseModel):

    claim_id: str

    decision: str

    approved_amount: float

    deducted_amount: float

    missing_docs: List[str]

    policy_refs: List[str]

    confidence: float

    explanation: str

    tools_used: List[str]