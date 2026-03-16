import python_weather
import asyncio
from smolagents import CodeAgent, LiteLLMModel, tool

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5-coder:7b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)

def fetch_weather_sync(location: str) -> str:
    async def get_weather():
        async with python_weather.Client(unit=python_weather.IMPERIAL) as client:
            weather = await client.get(location)
            return f"{weather.temperature}°F"
    return asyncio.run(get_weather())

@tool
def get_weather(location: str) -> str:

    """
    Get the current weather for a given location.
    Args:
        location (str): The location to get the weather for.
    """

    return fetch_weather_sync(location)

agent = CodeAgent(
    tools=[get_weather],
    model=model,
    add_base_tools=True,
    final_answer_checks=[],
    additional_authorized_imports=["requests", "json"],
)

result = agent.run("What is hotter now Tunisia or Paris?")
print(result)
