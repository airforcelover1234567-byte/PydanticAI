import asyncio

from dotenv import load_dotenv
from pydantic_ai import Agent

load_dotenv()

agent=Agent(
    "openai-chat:gpt-5.6-sol",
    instructions="You are a helpful coding assistant. You answer in 1-2 sentences"
)

async def main():
    result=await agent.run_async("What is the most used programming language?")
    print(result.output)

asyncio.run(main())