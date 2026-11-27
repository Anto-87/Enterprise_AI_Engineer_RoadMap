"""Tasks assigned to the agents."""
from crewai import Agent, Task


def create_research_task(agent: Agent, video_url: str) -> Task:
    return Task(
        description=(
            f"Fetch the transcript for this YouTube video: {video_url}\n"
            "Then produce research notes: the video's main topic, 5-8 key points, "
            "notable facts/examples/quotes, and a suggested outline for a blog post."
        ),
        expected_output="Structured research notes with topic, key points, examples and an outline.",
        agent=agent,
    )


def create_writing_task(agent: Agent, research_task: Task, tone: str) -> Task:
    return Task(
        description=(
            "Using the research notes, write a complete blog post in Markdown. "
            f"Tone: {tone}. Include a catchy title (H1), an intro, sections with H2 "
            "headings following the outline, and a short conclusion. "
            "Only use information from the research notes."
        ),
        expected_output="A complete blog post in Markdown, starting with an H1 title.",
        agent=agent,
        context=[research_task],
    )
