import re
from pathlib import PurePosixPath


MAX_DESCRIPTION_LENGTH = 155
HOME_DESCRIPTION = "记录计算机科学、算法、Linux、后端开发和工程实践的中文技术博客。"


def _strip_markdown(text):
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<https?://[^>]+>", "", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[`*_~#>|]", "", text)
    text = re.sub(r"^\s*(?:[-+*]|\d+[.)])\s+", "", text)
    text = re.sub(r'["<>&]', " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _extract_summary(markdown):
    parts = []
    in_fence = False

    for raw_line in markdown.splitlines():
        line = raw_line.strip()

        if line.startswith("```") or line.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or not line:
            continue
        if line.startswith(("<!--", "<div", "</div", "<script", "</script")):
            continue
        if line.startswith(("#", "|", "===")):
            continue

        cleaned = _strip_markdown(line)
        if len(cleaned) < 8:
            continue

        parts.append(cleaned)
        if len(" ".join(parts)) >= 90:
            break

    return " ".join(parts)


def _page_context(src_uri):
    path = PurePosixPath(src_uri)
    parents = [part for part in path.parts[:-1] if part not in {"docs"}]
    return " · ".join(parents[-2:])


def _truncate(text):
    if len(text) <= MAX_DESCRIPTION_LENGTH:
        return text
    return text[: MAX_DESCRIPTION_LENGTH - 1].rstrip("，。；、 ") + "。"


def on_page_markdown(markdown, page, **kwargs):
    if page.meta.get("description"):
        return markdown

    if page.file.src_uri == "index.md":
        page.meta["description"] = HOME_DESCRIPTION
        return markdown

    title = page.meta.get("title") or page.title or PurePosixPath(page.file.src_uri).stem
    context = _page_context(page.file.src_uri)
    summary = _extract_summary(markdown)

    prefix = f"{title}（{context}）" if context else title
    if summary:
        page.meta["description"] = _truncate(f"{prefix}：{summary}")
    else:
        page.meta["description"] = _truncate(
            f"{prefix}相关技术笔记，整理核心概念、常用配置、示例代码与实践方法。"
        )

    return markdown
