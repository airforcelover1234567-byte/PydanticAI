import asyncio

from dotenv import load_dotenv
from pydantic_ai import Agent

agent=Agent(
    "openai-chat:gpt-5.6-sol",
    instructions="You are a helpful coding assistant. You answer in 1-2 sentences"
)