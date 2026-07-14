# from fastapi import FastAPI

# from config import settings


# app = FastAPI(
#     title="Travel Reimbursement Agent"
# )


# @app.get("/")
# def health():

#     return {

#         "status": "running",

#         "model": settings.MODEL_NAME
#     }
from fastapi import FastAPI

from models import ClaimRequest

from services.travel_service import TravelService


app = FastAPI(
    title="Travel Reimbursement Agent"
)


@app.get("/")
def health():

    return {

        "status": "running"

    }


@app.post("/evaluate")
def evaluate_claim(

    claim: ClaimRequest

):

    result = TravelService.evaluate_claim(

        claim.model_dump()

    )

    return result