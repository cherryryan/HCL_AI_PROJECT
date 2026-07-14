from crewai import Task

from agents import travel_agent

from prompts.decision_prompt import DECISION_PROMPT


travel_task = Task(

    description="""
Evaluate the reimbursement claim.

Claim:

{claim}

Use the available tools.

Do not skip tool usage.

Always cite policy ids.

Return JSON only.
""",

    expected_output="""
JSON containing

claim_id

decision

approved_amount

deducted_amount

missing_docs

policy_refs

confidence

explanation

tools_used
""",

    agent=travel_agent
)