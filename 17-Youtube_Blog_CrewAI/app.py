import math

import streamlit as st

from crew import youtube_to_blog
from tools import search_channel_videos

st.set_page_config(page_title="Vid2Blog", page_icon="✍️", layout="centered")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:wght@400;600&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.block-container { max-width: 860px; padding-top: 2rem; }
.hero { text-align:center; padding: 1.5rem 0 1rem; }
.hero h1 { font-size: 2.4rem; font-weight: 700; margin: 0;
  background: linear-gradient(90deg,#6366f1,#ec4899); -webkit-background-clip:text;
  -webkit-text-fill-color: transparent; }
.hero p { color:#6b7280; margin-top:.4rem; }
.pill { display:inline-block; font-size:.75rem; padding:.15rem .6rem; border-radius:999px;
  background:#eef2ff; color:#4338ca; font-weight:600; margin-right:.4rem; }
.vcard { display:flex; gap:14px; align-items:center; padding:10px; border:1px solid #e5e7eb;
  border-radius:14px; margin-bottom:6px; background:rgba(127,127,127,.04); }
.vcard img { width:150px; border-radius:10px; flex-shrink:0; }
.vcard .t { font-weight:600; line-height:1.3; }
.vcard .m { color:#6b7280; font-size:.8rem; margin-top:4px; }
.article-wrap { border:1px solid #e5e7eb; border-radius:18px; padding:2rem 2.4rem;
  box-shadow:0 10px 30px rgba(0,0,0,.06); margin-top:1rem; }
.article-wrap h1 { font-family:'Lora',serif; font-size:2.1rem; line-height:1.25; }
.article-wrap h2 { font-family:'Lora',serif; font-size:1.4rem; margin-top:1.8rem; }
.article-wrap p, .article-wrap li { font-family:'Lora',serif; font-size:1.06rem; line-height:1.8; }
.stButton>button[kind="primary"] { background:linear-gradient(90deg,#6366f1,#ec4899); border:0; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(
    '<div class="hero"><h1>✍️ Vid2Blog</h1>'
    "<p>Turn any YouTube video into a polished blog post — by a Researcher &amp; Writer AI crew.</p></div>",
    unsafe_allow_html=True,
)

ss = st.session_state
ss.setdefault("results", [])
ss.setdefault("blog", None)
ss.setdefault("blog_video", None)


def fmt_duration(sec):
    if not sec:
        return ""
    m, s = divmod(int(sec), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def convert(url: str, tone: str, video: dict | None = None):
    with st.spinner("🔎 Researcher is reading the video… ✍️ Writer will draft the post next."):
        try:
            ss.blog = youtube_to_blog(url, tone)
            ss.blog_video = video or {"url": url}
        except Exception as e:
            ss.blog = None
            st.error(f"Could not convert this video: {e}")


tone = st.selectbox(
    "Tone", ["friendly and informative", "professional", "casual", "technical"], key="tone"
)
tab_channel, tab_url = st.tabs(["🔍 Search a channel", "🔗 Paste a video URL"])

with tab_channel:
    c1, c2 = st.columns([1, 2])
    handle = c1.text_input("Channel", placeholder="@mkbhd")
    query = c2.text_input("Search for", placeholder="e.g. iPhone camera review")
    auto = st.checkbox("Automatically convert the best match", value=True)
    if st.button("Search channel", type="primary", disabled=not (handle and query)):
        ss.blog = None
        try:
            with st.spinner("Searching channel…"):
                ss.results = search_channel_videos(handle, query)
        except Exception as e:
            ss.results = []
            st.error(str(e))
        else:
            if not ss.results:
                st.warning(f"No videos in {handle} matched “{query}”.")
            elif auto:
                top = ss.results[0]
                convert(top["url"], tone, top)

    if ss.results:
        st.markdown(f"##### {len(ss.results)} matching video(s)")
        for i, v in enumerate(ss.results):
            col_a, col_b = st.columns([5, 1.3], vertical_alignment="center")
            col_a.markdown(
                f'<div class="vcard"><img src="{v["thumbnail"]}"/><div>'
                f'<div class="t">{v["title"]}</div>'
                f'<div class="m">{v["channel"]} · {fmt_duration(v["duration"])}</div></div></div>',
                unsafe_allow_html=True,
            )
            if col_b.button("Convert", key=f"conv_{v['id']}"):
                convert(v["url"], tone, v)

with tab_url:
    url = st.text_input("YouTube video URL", placeholder="https://www.youtube.com/watch?v=...")
    if st.button("Generate blog post", type="primary", disabled=not url):
        ss.results = []
        convert(url, tone)

if ss.blog:
    words = len(ss.blog.split())
    minutes = max(1, math.ceil(words / 220))
    src = ss.blog_video or {}
    st.divider()
    st.markdown(
        f'<span class="pill">{words} words</span><span class="pill">{minutes} min read</span>'
        + (f'<span class="pill">{src["channel"]}</span>' if src.get("channel") else ""),
        unsafe_allow_html=True,
    )
    with st.container(border=True):
        st.markdown('<div class="article-wrap" style="border:0;box-shadow:none;padding:.5rem">', unsafe_allow_html=True)
        st.markdown(ss.blog)
        st.markdown("</div>", unsafe_allow_html=True)
    if src.get("url"):
        st.caption(f"Source video: {src['url']}")
    d1, d2 = st.columns(2)
    d1.download_button("⬇️ Download Markdown", ss.blog, file_name="blog_post.md", mime="text/markdown", use_container_width=True)
    with d2.popover("📋 Copy raw Markdown", use_container_width=True):
        st.code(ss.blog, language="markdown")
