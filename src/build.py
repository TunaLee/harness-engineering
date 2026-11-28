#!/usr/bin/env python3
"""하네스 엔지니어링 강의 덱 → docs/index.html

사용: python3 src/build.py
  docs/index.html   표지 · 목차 · 차시 간지(1장 ~ 8장) · 본문
  docs/dl/meeting_agent.zip · my_skill.zip · team_board.zip   실습 자료 (solution 제외)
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
    """labs/meeting_agent · labs/my_skill → docs/dl/<이름>.zip · 강사용 solution 폴더는 넣지 않는다."""
    dl = ROOT / "docs" / "dl"
    dl.mkdir(exist_ok=True)
    for name in ("meeting_agent", "my_skill", "team_board"):
        src = ROOT / "labs" / name
        with zipfile.ZipFile(dl / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(src.rglob("*")):
                rel = f.relative_to(src)
                skip = {"solution", "node_modules", "__pycache__", "test-results"} & set(rel.parts) or f.suffix == ".db"
                if f.is_file() and f.name != ".DS_Store" and not skip:
                    z.write(f, Path(name) / rel)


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
    import re
    import anim
    html = tpl.replace("{{DECK_TITLE}}", "하네스 엔지니어링").replace("{{SLIDES}}", "\n\n".join([art.DEFS] + p))
    html = re.sub(r"--d:\s*([\d.]+)s", lambda m: f"--d:{float(m.group(1)) * anim.SPEED:.2f}s", html)   # 카드 지연도 같은 속도로
    out.write_text(html)
    print("index.html", len(p), "장")


if __name__ == "__main__":
    build()
