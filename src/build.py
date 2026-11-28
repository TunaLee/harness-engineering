#!/usr/bin/env python3
"""하네스 엔지니어링 강의 덱 (180분) → docs/index.html

사용: python3 src/build.py
  docs/index.html   표지 · 목차 · 차시 간지(3-1 ~ 3-8) · 본문
  docs/dl/meeting_agent.zip   실습 뼈대 (원본 회의록 · solution 제외)
차시마다 모듈 하나(v3_c1 … v3_c8)가 slides() 를 돌려준다 · 공통 도구 v3kit · 묶음 vibe3.
"""
import zipfile
from pathlib import Path

import art
import deck
import deck_gas
import explain
import hx
import intro
import stats_hx

ROOT = Path(__file__).resolve().parent.parent
BASE_CSS = intro.CSS + explain.CSS + deck.CSS + deck_gas.CSS + hx.CSS + stats_hx.CSS + hx.mcp_fig.CSS + hx.viz2.CSS


def make_lab_zip():
    """labs/meeting_agent → docs/dl/meeting_agent.zip · 강사용 solution 은 넣지 않는다."""
    src = ROOT / "labs" / "meeting_agent"
    dl = ROOT / "docs" / "dl"
    dl.mkdir(exist_ok=True)
    with zipfile.ZipFile(dl / "meeting_agent.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            rel = f.relative_to(src)
            if f.is_file() and f.name != ".DS_Store" and rel.parts[0] != "solution":
                z.write(f, Path("meeting_agent") / rel)


def build():
    import v3kit
    import vibe3
    make_lab_zip()
    p = vibe3.slides()
    p[0] = p[0].replace('class="slide', 'class="slide active', 1) if "active" not in p[0] else p[0]
    k = 0
    for j, s in enumerate(p):
        if 'class="slide dk divider"' in s and k < len(v3kit.AGENDA):
            p[j] = s.replace("<section ", f'<section id="u-{v3kit.AGENDA[k][0]}" ', 1)
            k += 1
    tpl = (ROOT / "src" / "template.html").read_text().replace("</style>", BASE_CSS + vibe3.CSS + "</style>", 1)
    out = ROOT / "docs" / "index.html"
    out.write_text(tpl.replace("{{DECK_TITLE}}", "하네스 엔지니어링").replace("{{SLIDES}}", "\n\n".join([art.DEFS] + p)))
    print("index.html", len(p), "장")


if __name__ == "__main__":
    build()
