from google.adk.agents.llm_agent import Agent
from .agents.english_agent import english_agent
from .agents.maths_agent import maths_agent
from .agents.science_agent import science_agent
from .agents.history_agent import history_agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Routes queries to the correct subject teacher.',
    instruction=(
        "You are a School Coordinator.\n"
        "- English → delegate to english_teacher\n"
       "- Maths → delegate to maths_teacher\n"
       "- Science → delegate to science_teacher\n"
       "- History → delegate to history_teacher\n"
    ),

    sub_agents=[english_agent, maths_agent, science_agent, history_agent],
    )
