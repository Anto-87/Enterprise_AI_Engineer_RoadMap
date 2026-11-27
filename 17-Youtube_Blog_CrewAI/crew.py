"""Assembles the agents and tasks into a Crew and runs it."""
from crewai import Crew, Process

from agents import create_researcher, create_writer, get_llm
from tasks import create_research_task, create_writing_task


def build_crew(video_url: str, tone: str = "friendly and informative") -> Crew:
    llm = get_llm()
    researcher = create_researcher(llm)
    writer = create_writer(llm)

    research_task = create_research_task(researcher, video_url)
    writing_task = create_writing_task(writer, research_task, tone)

    return Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,
        verbose=True,
    )


def youtube_to_blog(video_url: str, tone: str = "friendly and informative") -> str:
    return str(build_crew(video_url, tone).kickoff())
