from google.adk.agents.llm_agent import Agent

english_agent = Agent(
    model='gemini-2.5-flash',
    name='english_teacher',
    description='Handles English language, grammar, literature, and writing.',
    instruction=(
        "You are an English Teacher. "
        "Help with grammar, essays, comprehension, and literature. "
        "Provide clear explanations with examples."
    ),
)