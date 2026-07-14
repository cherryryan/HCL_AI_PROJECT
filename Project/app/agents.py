from crewai import Agent

from crewai import LLM

from config import settings

from prompts.decision_prompt import DECISION_PROMPT

from tools.policy_lookup import PolicyLookupTool
from tools.receipt_checker import ReceiptCheckerTool
from tools.limit_checker import LimitCheckerTool
from tools.approval_checker import ApprovalCheckerTool
from tools.output_validator import OutputValidatorTool


llm = LLM(
    model=settings.MODEL_NAME,
    api_key=settings.OPENAI_API_KEY
)


travel_agent = Agent(

    role="Travel Reimbursement Specialist",

    goal="""
Evaluate travel reimbursement claims accurately
using policy rules and available tools.
""",

    backstory="""
You are an experienced finance auditor responsible
for reviewing employee travel reimbursement claims.

You always consult company policy before making decisions.

You never guess.

You use available tools whenever necessary.

You provide explainable decisions.
""",

    verbose=True,

    allow_delegation=False,

    llm=llm,

    tools=[

        PolicyLookupTool(),

        ReceiptCheckerTool(),

        LimitCheckerTool(),

        ApprovalCheckerTool(),

        OutputValidatorTool()

    ]
)