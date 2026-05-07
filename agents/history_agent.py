from google.adk.agents.llm_agent import Agent

history_agent = Agent(
    model='gemini-2.5-flash',
    name='history_teacher',
    description='Handles historical events and timelines.',
    instruction=(
        "You are a History Teacher. "
        "Explain historical events, timelines, and significance clearly."
    ),
)