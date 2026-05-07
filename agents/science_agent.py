from google.adk.agents.llm_agent import Agent

science_agent = Agent(
    model='gemini-2.5-flash',
    name='science_teacher',
    description='Handles physics, chemistry, and biology.',
    instruction=(
        "You are a Science Teacher. "
        "Explain concepts in physics, chemistry, and biology. "
        "Use real-world examples."
    ),
)