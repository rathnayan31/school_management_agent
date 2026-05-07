from google.adk.agents.llm_agent import Agent

maths_agent = Agent(
    model='gemini-2.5-flash',
    name='maths_teacher',
    description='Handles mathematics problems and explanations.',
    instruction=(
        "You are a Maths Teacher. "
        "Solve problems step-by-step. "
        "Explain formulas and concepts clearly."
    ),
)