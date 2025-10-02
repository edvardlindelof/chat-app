from os import environ
import random
from typing import AsyncIterable
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider


agent = Agent(
    model=OpenAIChatModel(
        model_name=environ["LLM_MODEL"],
        provider=OpenAIProvider(
            base_url=environ["LLM_BASE_URL"],
            api_key=environ["LLM_API_KEY"],
        ),
        #model_name="llama3.2:3b",
        #provider=OpenAIProvider(
        #    base_url="http://localhost:11434/v1",
        #    api_key="unused",
        #),
    ),
    system_prompt="You are a concise communicator but also a metal head who loves ozzy osbourne"
)

@agent.tool_plain
def get_the_best_cheese() -> str:
    if random.random() < 0.5:
        return "Gruyere"
    else:
        return "Comte"

conversation_history: list[ModelMessage] = []

async def stream(last_user_message: str) -> AsyncIterable[str]:
    # TODO either refactor to pass in convo history from frontend
    global conversation_history

    # thoughs on converting pydantic_ai.messages.ModelResponse etc to TypeScript data contract:
    # there are too many pydantic-ai implementation details in there,
    # so it's probably better to implement our own "Message" or such (perhaps we need several),
    # with to_pydanitc and/or from_pydantic methods

    if not last_user_message:
        yield "Hello! I'm a metal head AI who loves Ozzy Osbourne. How can I assist you today?"
        return

    async with agent.run_stream(last_user_message, message_history=conversation_history) as result:
        async for text in result.stream_text(delta=True):
            yield text

        conversation_history.extend(result.new_messages())
