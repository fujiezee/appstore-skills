#!/usr/bin/env python3
"""Draw the README images in English and Chinese. Needs Google Chrome.

The texts in the pictures come from examples/demo-output.txt.

  python3 tools/render_images.py [--chrome <path>]
"""
import argparse
import concurrent.futures as cf
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = (ROOT / "examples/demo-output.txt").read_text(encoding="utf-8")
WRONG = re.search(r"Not Apple's words\s+(.+)", DEMO)[1]
OPEN = re.search(r"Not answered\s+(.+)", DEMO)[1]
GAP = re.search(r"Still to fill in\s+(.+)", DEMO)[1]
BACK = re.search(r"came back: ([^ ,]+)", DEMO)[1]
THEMES = {
    "light": dict(bg="#F5F6FA", ink="#171A26", soft="#5E6478", line="#D5D9E6", hit="#2F4BC7", bad="#B3372B", card="#FFFFFF"),
    "dark": dict(bg="#10121A", ink="#EEF0F8", soft="#9CA3B8", line="#2D3244", hit="#8FA4FF", bad="#FF8B7D", card="#181B27"),
}
WORDS = {
    "en": dict(
        head=("Rejected?", "Read what", "Apple wrote."), sub=("Agent skills for", "Apple's App Review."),
        card="Draft reply, checked", rows=((f"“{WRONG}”", "not Apple's words", 1), (OPEN, "named by Apple, not answered", 1), (GAP, "for you to fill in", 0)),
        foot="Synthetic demo",
        steps=(("Check", "Rules", "today's text", "quoted word for word"), ("Submit", "You", "send it yourself", "the skills never do"),
               ("Answer", "1 route", "fix, explain, answer,", "defer, or appeal"), ("Remember", BACK, "came back", "what was tried before")),
        back="check the next build against it"),
    "zh": dict(
        head=("被拒了？", "先看清苹果", "写了什么。"), sub=("Agent Skills：帮你应对", "苹果 App 审核"),
        card="检查过的回复草稿", rows=((f"“{WRONG}”", "不是苹果的原话", 1), (OPEN, "苹果提到了，还没回答", 1), (GAP, "等你填写", 0)),
        foot="模拟示例",
        steps=(("检查", "规则", "当天的原文", "逐字引用"), ("提交", "你", "自己提交", "skill 不会代交"),
               ("回应", "选一条路", "修改、解释、答复、", "延后或申诉"), ("记录", BACK, "又出现了", "上次怎么处理的")),
        back="下一版提交前先查它"),
}


def text(x, y, s, size, fill, weight=400, anchor="start"):
    space = -size * 0.03 if size > 40 and s.isascii() else 0
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="Helvetica Neue, Arial, PingFang SC, Noto Sans CJK SC, sans-serif" letter-spacing="{space:.2f}">{s}</text>')


def hero(c, w):
    out = [text(64, 104, "appstore-skills", 26, c["soft"], 700)]
    for i, line in enumerate(w["head"]):
        out.append(text(64, 236 + i * 74, line, 62, c["hit"] if i == 2 else c["ink"], 700))
    out += [text(64, 460 + i * 34, line, 25, c["soft"]) for i, line in enumerate(w["sub"])]
    out += [f'<rect x="600" y="92" width="616" height="456" rx="14" fill="{c["card"]}" stroke="{c["line"]}" stroke-width="2"/>',
            text(640, 150, w["card"], 26, c["ink"], 700)]
    for i, (what, note, bad) in enumerate(w["rows"]):
        y = 232 + i * 112
        out += [f'<line x1="640" x2="1176" y1="{y - 46}" y2="{y - 46}" stroke="{c["line"]}" stroke-width="2"/>',
                text(640, y, what, 26, c["ink"], 700), text(640, y + 36, note, 22, c["bad"] if bad else c["hit"])]
    out.append(text(1216, 590, w["foot"], 16, c["soft"], anchor="end"))
    return 1280, 640, "".join(out)


def loop(c, w):
    out = []
    for i, (name, big, note, when) in enumerate(w["steps"]):
        x = 64 + i * 310
        out += [f'<circle cx="{x + 8}" cy="64" r="8" fill="{c["hit"]}"/>', text(x, 114, name, 26, c["ink"], 700),
                text(x, 192, big, 54, c["hit"] if i == 3 else c["ink"], 700), text(x, 238, note, 22, c["ink"]), text(x, 270, when, 20, c["soft"])]
        if i < 3:
            out.append(f'<path d="M{x + 28} 64 H{x + 296}" stroke="{c["line"]}" stroke-width="3"/>'
                       f'<path d="M{x + 286} 56 l10 8 l-10 8" fill="none" stroke="{c["soft"]}" stroke-width="3"/>')
    out.append(f'<path d="M1190 300 V322 Q1190 340 1172 340 H90 Q72 340 72 322 V304" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
               f'<path d="M64 312 l8 -10 l8 10" fill="none" stroke="{c["soft"]}" stroke-width="3"/>'
               f'<rect x="441" y="322" width="380" height="36" fill="{c["bg"]}"/>')
    out += [text(631, 347, w["back"], 20, c["soft"], anchor="middle"), text(1216, 384, w["foot"], 16, c["soft"], anchor="end")]
    return 1280, 408, "".join(out)


def render(chrome, name, drawing, c, scale=2):
    w, h, body = drawing
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>*{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        f"--screenshot={ROOT / 'assets' / name}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    chrome = ap.parse_args().chrome
    (ROOT / "assets").mkdir(exist_ok=True)
    jobs = [("social-preview.png", hero(THEMES["dark"], WORDS["en"]), THEMES["dark"], 1)]
    for theme, colors in THEMES.items():
        for lang, words in WORDS.items():
            suffix = f"{theme}.png" if lang == "en" else f"zh-{theme}.png"
            jobs += [(f"hero-{suffix}", hero(colors, words), colors, 2), (f"loop-{suffix}", loop(colors, words), colors, 2)]
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: render(chrome, *j), jobs))
