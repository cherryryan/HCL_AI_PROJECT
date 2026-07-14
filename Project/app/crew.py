from crewai import Crew

from crewai import Process

from agents import travel_agent

from tasks import travel_task


travel_crew = Crew(

    agents=[

        travel_agent

    ],

    tasks=[

        travel_task

    ],

    process=Process.sequential,

    verbose=True
)