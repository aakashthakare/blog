import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

import markdown
import yaml
from bs4 import BeautifulSoup
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/blogger"]
REPO_RAW_BASE = "https://raw.githubusercontent.com/aakashthakare/blog/main"


def get_service():
    creds = Credentials.from_authorized_user_file(os.environ["TOKEN_FILE"], SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
    return build("blogger", "v3", credentials=creds)


def parse_markdown(md_path: Path):
    text = md_path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.DOTALL)
    if not match:
        return {}, text
    meta = yaml.safe_load(match.group(1)) or {}
    body = match.group(2)
    return meta, body


def write_post_id(md_path: Path, post_id: str):
    text = md_path.read_text(encoding="utf-8")
    match = re.match(r"^(---\s*\n)(.*?)(\n---\s*\n?.*)$", text, re.DOTALL)
    if not match:
        return
    fm = match.group(2)
    if re.search(r"^post\s*:", fm, re.MULTILINE):
        fm = re.sub(r"^post\s*:.*$", f"post: {post_id}", fm, flags=re.MULTILINE)
    else:
        fm = f"{fm}\npost: {post_id}"
    md_path.write_text(f"{match.group(1)}{fm}{match.group(3)}", encoding="utf-8")


def render_html(body: str, slug: str) -> str:
    html = markdown.markdown(body, extensions=["fenced_code", "tables", "codehilite"])
    soup = BeautifulSoup(html, "html.parser")
    for img in soup.find_all("img"):
        src = img.get("src", "")
        if src and not src.startswith(("http://", "https://", "data:")):
            clean = src.lstrip("./")
            encoded = quote(f"blogposts/{slug}/{clean}", safe="/")
            img["src"] = f"{REPO_RAW_BASE}/{encoded}"
    return str(soup)


def resolve_md_path(target: str) -> tuple[Path, str]:
    p = Path(target.rstrip("/"))
    if p.is_file():
        return p, p.parent.name
    slug = p.name
    return p / f"{slug}.md", slug


def sync_post(target: str):
    md_path, slug = resolve_md_path(target)
    if not md_path.exists():
        print(f"Skipping (file not found): {md_path}")
        return

    meta, body = parse_markdown(md_path)
    title = str(meta.get("title") or slug)
    is_draft = bool(meta.get("draft", False))
    post_id = str(meta["post"]).strip() if meta.get("post") is not None else None

    raw_labels = meta.get("labels", "")
    if isinstance(raw_labels, list):
        labels = [str(x).strip() for x in raw_labels if str(x).strip()]
    else:
        labels = [x.strip() for x in str(raw_labels or "").split(",") if x.strip()]

    html_content = render_html(body, slug)
    blog_id = os.environ["BLOG_ID"]
    service = get_service()
    posts = service.posts()

    payload = {
        "kind": "blogger#post",
        "title": title,
        "content": html_content,
        "labels": labels,
    }

    if not post_id:
        created = posts.insert(blogId=blog_id, isDraft=is_draft, body=payload).execute()
        new_id = created["id"]
        write_post_id(md_path, new_id)
        print(f"Created {'draft' if is_draft else 'live'} post '{title}' (ID: {new_id})")
        return

    posts.update(blogId=blog_id, postId=post_id, body=payload).execute()
    remote = posts.get(blogId=blog_id, postId=post_id, view="ADMIN").execute()
    status = remote.get("status")

    if is_draft and status == "LIVE":
        posts.revert(blogId=blog_id, postId=post_id).execute()
        print(f"Updated and reverted '{title}' (ID: {post_id}) to DRAFT")
    elif not is_draft and status == "DRAFT":
        published = posts.publish(blogId=blog_id, postId=post_id).execute()
        print(f"Updated and published '{title}' at {published.get('url')}")
    else:
        print(f"Updated '{title}' (ID: {post_id}, status: {status})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python3 sync_blogger.py <blogposts/<slug> | blogposts/<slug>/<slug>.md>")
    sync_post(sys.argv[1])