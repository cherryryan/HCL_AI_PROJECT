from typing import Type
from pydantic import BaseModel, Field
from crewai.tools import BaseTool

from data.policy import POLICY


class PolicyLookupInput(BaseModel):
    query: str = Field(..., description="Claim category or policy query")

class PolicyLookupTool(BaseTool):
    name: str = "Policy Lookup Tool"
    description: str = "..."
    args_schema: Type[BaseModel] = PolicyLookupInput


    def _run(self, query: str):

        query = query.lower()

        matches = []

        for block in POLICY.split("POL-"):
            if query in block.lower():
                matches.append("POL-" + block.strip())

        return {
            "query": query,
            "matches": matches
        }