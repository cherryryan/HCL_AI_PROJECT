import json

from crew import travel_crew


class TravelService:

    @staticmethod
    def evaluate_claim(claim: dict):

        result = travel_crew.kickoff(

            inputs={

                "claim": json.dumps(

                    claim,

                    indent=2

                )

            }

        )

        return result