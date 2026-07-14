import json

from crew import travel_crew

claim = {

    "claim_id": "CLM-001",

    "employee": "A. Rivera",

    "trip_start": "2026-06-10",

    "trip_end": "2026-06-12",

    "submitted": "2026-06-20",

    "items": [

        {

            "category": "airfare",

            "description": "Economy Flight",

            "amount": 420,

            "receipt": True

        },

        {

            "category": "lodging",

            "description": "Hotel",

            "amount": 360,

            "receipt": True

        }

    ]
}


result = travel_crew.kickoff(

    inputs={

        "claim": json.dumps(claim, indent=2)

    }

)

print(result)