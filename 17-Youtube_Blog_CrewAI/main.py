"""Command-line entry point: python main.py <youtube-url> [tone]"""
import sys

from crew import youtube_to_blog


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Usage: python main.py <youtube-url> [tone]")
    url = sys.argv[1]
    tone = sys.argv[2] if len(sys.argv) > 2 else "friendly and informative"

    blog = youtube_to_blog(url, tone)
    with open("blog_post.md", "w", encoding="utf-8") as f:
        f.write(blog)
    print("\n" + blog)
    print("\nSaved to blog_post.md")


if __name__ == "__main__":
    main()
