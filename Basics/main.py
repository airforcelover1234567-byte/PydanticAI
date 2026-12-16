import asyncio

from pathlib import Path
from dotenv import load_dotenv
from pydantic_ai import Agent

env_path=Path(__file__).resolve().parent/ ".env"
load_dotenv(env_path)

agent=Agent(
    "openai-chat:gpt-5.6-sol",
    instructions="You are a helpful coding assistant. You answer in 1-2 sentences",
)

async def main():
    result=await agent.run("What is the most used programming language?")
    print(result.output)

if __name__=="__main__":
    asyncio.run(main())
