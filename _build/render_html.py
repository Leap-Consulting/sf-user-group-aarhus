#!/usr/bin/env python3
"""Render markdown files to Snowflake-themed HTML for LEAP Denmark."""

import os
import re
import markdown

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_DIR = os.path.join(PROJECT_DIR, "html")
EXERCISES_DIR = os.path.join(PROJECT_DIR, "exercises")

# --- Files to render ---
# (source_path, output_path, is_root_level)
MD_FILES = []

# README
MD_FILES.append((
    os.path.join(PROJECT_DIR, "README.md"),
    os.path.join(HTML_DIR, "README.html"),
    False,
))

# Exercises
for f in sorted(os.listdir(EXERCISES_DIR)):
    if f.endswith(".md"):
        MD_FILES.append((
            os.path.join(EXERCISES_DIR, f),
            os.path.join(HTML_DIR, f.replace(".md", ".html")),
            False,
        ))

# Presenter guide -> project root
MD_FILES.append((
    os.path.join(PROJECT_DIR, "presenter-guide.md"),
    os.path.join(PROJECT_DIR, "presenter-guide.html"),
    True,
))

# --- Build nav links ---
NAV_LINKS_HTML = []  # For files inside html/
NAV_LINKS_ROOT = []  # For presenter-guide at root

for src, out, is_root in MD_FILES:
    basename = os.path.basename(out)
    name = os.path.splitext(os.path.basename(src))[0]

    if "README" in name:
        label = "Lab Guide"
    elif "presenter" in name:
        label = "Presenter Guide"
    elif "exercise-1" in name:
        label = "Ex 1: Getting Started"
    elif "exercise-2" in name:
        label = "Ex 2: Semantic Views"
    elif "exercise-3" in name:
        label = "Ex 3: Cortex Agents"
    elif "exercise-4" in name:
        label = "Ex 4: DT & Streamlit"
    else:
        label = name.replace("-", " ").title()

    if is_root:
        NAV_LINKS_HTML.append((f"../presenter-guide.html", label))
        NAV_LINKS_ROOT.append(("presenter-guide.html", label))
    else:
        NAV_LINKS_HTML.append((basename, label))
        NAV_LINKS_ROOT.append((f"html/{basename}", label))


def build_nav(links, active_file):
    """Build HTML nav string."""
    items = []
    for href, label in links:
        active = ""
        if os.path.basename(href) == os.path.basename(active_file):
            active = ' class="active"'
        items.append(f'        <a href="{href}"{active}>{label}</a>')
    return "\n".join(items)


CSS = """
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        line-height: 1.6;
        color: #1a1a2e;
        background: #f8f9fa;
    }
    .nav {
        position: fixed;
        top: 0;
        left: 0;
        width: 240px;
        height: 100vh;
        background: #1a1a2e;
        padding: 20px 0;
        overflow-y: auto;
        z-index: 100;
    }
    .nav-logo {
        color: #29B5E8;
        font-size: 14px;
        font-weight: 700;
        padding: 0 16px 16px;
        border-bottom: 1px solid #2a2a4e;
        margin-bottom: 12px;
    }
    .nav a {
        display: block;
        color: #a0a0c0;
        text-decoration: none;
        padding: 8px 16px;
        font-size: 13px;
        transition: all 0.2s;
    }
    .nav a:hover { color: #fff; background: #2a2a4e; }
    .nav a.active { color: #29B5E8; background: #2a2a4e; border-left: 3px solid #29B5E8; }
    .container {
        margin-left: 240px;
        max-width: 860px;
        padding: 40px 48px;
    }
    h1 { font-size: 28px; margin: 24px 0 16px; color: #1a1a2e; border-bottom: 2px solid #29B5E8; padding-bottom: 8px; }
    h2 { font-size: 22px; margin: 28px 0 12px; color: #1a1a2e; }
    h3 { font-size: 18px; margin: 20px 0 8px; color: #333; }
    p { margin: 8px 0; }
    ul, ol { margin: 8px 0 8px 24px; }
    li { margin: 4px 0; }
    table { border-collapse: collapse; width: 100%; margin: 16px 0; }
    th, td { border: 1px solid #ddd; padding: 10px 14px; text-align: left; font-size: 14px; }
    th { background: #1a1a2e; color: #fff; }
    tr:nth-child(even) { background: #f0f4f8; }
    code { background: #e8edf2; padding: 2px 6px; border-radius: 3px; font-size: 13px; }
    pre {
        background: #1a1a2e;
        color: #e0e0e0;
        padding: 16px 20px;
        border-radius: 6px;
        overflow-x: auto;
        margin: 12px 0;
        position: relative;
        font-size: 13px;
        line-height: 1.5;
    }
    pre code { background: none; padding: 0; color: inherit; }
    .copy-btn {
        position: absolute;
        top: 8px;
        right: 8px;
        background: #29B5E8;
        color: #fff;
        border: none;
        padding: 4px 12px;
        border-radius: 4px;
        cursor: pointer;
        font-size: 12px;
    }
    .copy-btn:hover { background: #1a9fd4; }
    blockquote {
        border-left: 4px solid #29B5E8;
        padding: 8px 16px;
        margin: 12px 0;
        background: #f0f7fc;
        color: #333;
    }
    strong { font-weight: 600; }
    a { color: #29B5E8; }
    a:hover { color: #1a9fd4; }
    @media (max-width: 900px) {
        .nav { width: 100%; height: auto; position: relative; }
        .container { margin-left: 0; padding: 20px; }
    }
"""

JS = """
    document.addEventListener('DOMContentLoaded', function() {
        document.querySelectorAll('pre').forEach(function(block) {
            var btn = document.createElement('button');
            btn.className = 'copy-btn';
            btn.textContent = 'Copy';
            btn.addEventListener('click', function() {
                var code = block.querySelector('code') || block;
                navigator.clipboard.writeText(code.textContent).then(function() {
                    btn.textContent = 'Copied!';
                    setTimeout(function() { btn.textContent = 'Copy'; }, 2000);
                });
            });
            block.style.position = 'relative';
            block.appendChild(btn);
        });
    });
"""


def rewrite_links_html_dir(html_body):
    """Rewrite .md links for files inside html/ directory."""
    # exercises/exercise-N-*.md -> exercise-N-*.html
    html_body = re.sub(
        r'href="exercises/([^"]+)\.md"',
        r'href="\1.html"',
        html_body,
    )
    # exercise-N-*.md -> exercise-N-*.html (same-dir links)
    html_body = re.sub(
        r'href="(exercise-[^"]+)\.md"',
        r'href="\1.html"',
        html_body,
    )
    # ../README.md -> README.html
    html_body = re.sub(
        r'href="\.\./README\.md"',
        r'href="README.html"',
        html_body,
    )
    # ../presenter-guide.md -> ../presenter-guide.html
    html_body = re.sub(
        r'href="\.\./presenter-guide\.md"',
        r'href="../presenter-guide.html"',
        html_body,
    )
    return html_body


def rewrite_links_root(html_body):
    """Rewrite .md links for files at project root (presenter guide)."""
    # exercises/exercise-N-*.md -> html/exercise-N-*.html
    html_body = re.sub(
        r'href="exercises/([^"]+)\.md"',
        r'href="html/\1.html"',
        html_body,
    )
    # exercise-N-*.md -> html/exercise-N-*.html
    html_body = re.sub(
        r'href="(exercise-[^"]+)\.md"',
        r'href="html/\1.html"',
        html_body,
    )
    # README.md -> html/README.html
    html_body = re.sub(
        r'href="README\.md"',
        r'href="html/README.html"',
        html_body,
    )
    return html_body


def render_file(src_path, out_path, is_root, active_basename):
    """Render a single markdown file to HTML."""
    with open(src_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    html_body = markdown.markdown(
        md_content,
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
    )

    # Rewrite links based on output location
    if is_root:
        html_body = rewrite_links_root(html_body)
        nav_html = build_nav(NAV_LINKS_ROOT, active_basename)
    else:
        html_body = rewrite_links_html_dir(html_body)
        nav_html = build_nav(NAV_LINKS_HTML, active_basename)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cortex Code Lab — LEAP Denmark</title>
    <style>{CSS}</style>
</head>
<body>
    <nav class="nav">
        <div class="nav-logo">Cortex Code Lab<br>LEAP Denmark</div>
{nav_html}
    </nav>
    <div class="container">
{html_body}
    </div>
    <script>{JS}</script>
</body>
</html>"""

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  {os.path.relpath(out_path, PROJECT_DIR)}")


def main():
    print("Rendering HTML files...")
    for src, out, is_root in MD_FILES:
        if not os.path.exists(src):
            print(f"  SKIP (not found): {os.path.relpath(src, PROJECT_DIR)}")
            continue
        render_file(src, out, is_root, os.path.basename(out))

    print(f"\nDone. {len(MD_FILES)} files processed.")


if __name__ == "__main__":
    main()
