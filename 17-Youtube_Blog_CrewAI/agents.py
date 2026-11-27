"""LLM configuration and the two agents: Blog Researcher and Blog Writer."""
import os

from dotenv import load_dotenv
from crewai import LLM, Agent

from tools import fetch_transcript

load_dotenv()  # reads OPENAI_API_KEY / OPENAI_MODEL_NAME from the .env file


def get_llm() -> LLM:
    """OpenAI LLM shared by both agents; key comes from the .env file."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key.startswith("your-key"):
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to the .env file.")
    model = os.getenv("OPENAI_MODEL_NAME", "gpt-4o-mini")
    return LLM(model=f"openai/{model}", api_key=api_key, temperature=0.3)


def create_researcher(llm: LLM) -> Agent:
    return Agent(
        llm=llm,
        role="Blog Researcher",
        goal="Extract the key ideas, facts and structure from a YouTube video transcript",
        backstory=(
            "You are a meticulous researcher. You read video transcripts closely "
            "and produce accurate, well-organised research notes without inventing facts."
        ),
        tools=[fetch_transcript],
        verbose=True,
    )


def create_writer(llm: LLM) -> Agent:
    return Agent(
        llm=llm,
        role="Blog Writer",
        goal="Turn research notes into an engaging, well-structured blog post",
        backstory=(
            "You are a skilled content writer who turns raw notes into clear, "
            "readable blog posts with strong headlines and logical flow."
        ),
        verbose=True,
    )
