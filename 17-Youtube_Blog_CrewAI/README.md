# YouTube → Blog (CrewAI)

Paste a YouTube URL and get a Markdown blog post, produced by two CrewAI agents:

1. **Blog Researcher** – fetches the transcript (via a tool) and writes structured research notes.
2. **Blog Writer** – turns those notes into a finished blog post.

## Run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
# put your OpenAI key in .env (OPENAI_API_KEY=...)
streamlit run app.py
```

CLI alternative: `python main.py <youtube-url> [tone]` (writes `blog_post.md`).

Files:
- `tools.py` – YouTube transcript tool + channel search (`@handle` + keywords, via yt-dlp)
- `agents.py` – OpenAI LLM setup (key from `.env`) + researcher and writer agents
- `tasks.py` – research and writing tasks
- `crew.py` – builds and runs the Crew
- `main.py` – CLI entry point
- `app.py` – Streamlit UI
Note: the video must have captions/transcript available.
