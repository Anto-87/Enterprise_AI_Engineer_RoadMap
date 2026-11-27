"""Tools available to the agents."""
import re
from urllib.parse import urlparse, parse_qs, quote_plus

from crewai.tools import tool
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url: str) -> str:
    """Pull the 11-character video id out of any common YouTube URL form."""
    parsed = urlparse(url.strip())
    if parsed.hostname in ("youtu.be", "www.youtu.be"):
        return parsed.path.lstrip("/")[:11]
    if parsed.hostname and "youtube.com" in parsed.hostname:
        if parsed.path == "/watch":
            return parse_qs(parsed.query).get("v", [""])[0]
        m = re.match(r"^/(embed|shorts|live|v)/([\w-]{11})", parsed.path)
        if m:
            return m.group(2)
    if re.fullmatch(r"[\w-]{11}", url.strip()):
        return url.strip()
    raise ValueError(f"Could not find a YouTube video id in: {url}")


def search_channel_videos(handle: str, query: str, limit: int = 6) -> list[dict]:
    """Search a channel (e.g. '@mkbhd') for videos matching `query`.

    Uses YouTube's own in-channel search via yt-dlp (no API key needed).
    Returns dicts with id, title, url, thumbnail, duration, channel.
    """
    from yt_dlp import YoutubeDL

    handle = handle.strip()
    if not handle.startswith("@"):
        raise ValueError("Channel name must start with '@' (e.g. @mkbhd).")
    if not query.strip():
        raise ValueError("Please enter something to search for.")

    opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "playlistend": limit,
        "skip_download": True,
    }
    search_url = f"https://www.youtube.com/{handle}/search?query={quote_plus(query.strip())}"
    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(search_url, download=False)

    results = []
    for e in (info or {}).get("entries", []) or []:
        if not e or not e.get("id"):
            continue
        thumbs = e.get("thumbnails") or []
        results.append(
            {
                "id": e["id"],
                "title": e.get("title") or "Untitled",
                "url": f"https://www.youtube.com/watch?v={e['id']}",
                "thumbnail": thumbs[-1]["url"] if thumbs else f"https://i.ytimg.com/vi/{e['id']}/hqdefault.jpg",
                "duration": e.get("duration"),
                "channel": e.get("channel") or handle,
            }
        )
    return results[:limit]


@tool("YouTube Transcript Fetcher")
def fetch_transcript(video_url: str) -> str:
    """Fetch the full text transcript of a YouTube video given its URL."""
    video_id = extract_video_id(video_url)
    segments = YouTubeTranscriptApi().fetch(video_id)
    return " ".join(s.text for s in segments)
