#!/usr/bin/env python3
"""README.md 진행 현황 + REVIEW_INDEX.md 자동 생성.

프로그래머스-JAVA/{레벨}/{번호. 제목}/ , 프로그래머스-SQL/{레벨}/{번호. 제목}/ 폴더를 읽어서
README.md 안의 마커 사이 내용을 다시 만든다.

  <!-- BADGES:START --> ... <!-- BADGES:END -->
  <!-- PROGRESS:START --> ... <!-- PROGRESS:END -->

마커 밖의 내용은 건드리지 않으니 자유롭게 수정해도 된다.
"""
import html
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
REVIEW_INDEX = ROOT / "REVIEW_INDEX.md"

LANGS = [  # (표시 이름, 폴더 이름)
    ("JAVA", "프로그래머스-JAVA"),
    ("SQL", "프로그래머스-SQL"),
]
HEARTS = {"0": "🩷", "1": "🧡", "2": "💛", "3": "💚", "4": "🩵", "5": "💜"}
LESSON_URL = "https://school.programmers.co.kr/learn/courses/30/lessons/{}"


def link(path: Path) -> str:
    """레포 루트 기준 상대 경로를 URL 인코딩 (백준허브 폴더명의 특수 공백 대응)."""
    return "/".join(quote(part) for part in path.relative_to(ROOT).parts)


def clean(title: str) -> str:
    return re.sub(r"\s+", " ", title.replace(" ", " ")).strip()


def heart(level: str) -> str:
    return HEARTS.get(level, "🤍")


def collect():
    data = []  # [(label, base_dir, {level: [problem, ...]})]
    for label, dirname in LANGS:
        base = ROOT / dirname
        if not base.is_dir():
            continue
        levels = {}
        level_dirs = sorted(
            (d for d in base.iterdir() if d.is_dir() and d.name.isdigit()),
            key=lambda d: int(d.name),
        )
        for lv in level_dirs:
            problems = []
            for p in lv.iterdir():
                m = re.match(r"(\d+)\.(.*)", p.name)
                if not (p.is_dir() and m):
                    continue
                reviews = sorted(
                    (f for f in p.iterdir()
                     if f.is_file() and f.suffix.lower() == ".md" and f.name.lower() != "readme.md"),
                    key=lambda f: (f.name.casefold(), f.name),
                )
                problems.append(
                    {"id": int(m.group(1)), "title": clean(m.group(2)), "path": p, "reviews": reviews}
                )
            problems.sort(key=lambda x: x["id"])
            if problems:
                levels[lv.name] = problems
        if levels:
            data.append((label, base, levels))
    return data


def render_badges(data) -> str:
    total = sum(len(ps) for _, _, levels in data for ps in levels.values())
    all_levels = sorted({int(lv) for _, _, levels in data for lv in levels})
    if all_levels:
        lv_range = f"{all_levels[0]}~{all_levels[-1]}" if len(all_levels) > 1 else str(all_levels[0])
    else:
        lv_range = "-"
    return "\n".join([
        f"![Problems](https://img.shields.io/badge/Solved-{total}_Problems-BDE0FE?style=flat-square&logoColor=white)",
        f"![Levels](https://img.shields.io/badge/Lv.-{quote(lv_range)}-CDB4DB?style=flat-square&logoColor=white)",
    ])


def render_progress(data) -> str:
    out = ['<h2 align="center">Progress</h2>']
    for label, base, levels in data:
        lang_total = sum(len(ps) for ps in levels.values())
        out += [
            f'<h3 align="center">{label}</h3>',
            '<table align="center">',
            '<thead><tr><th align="center" width="160">Level</th><th align="center" width="160">Problems</th></tr></thead>',
            "<tbody>",
        ]
        for lv, ps in levels.items():
            out.append(
                f'<tr><td align="center">{heart(lv)} <a href="{link(base / lv)}"><b>Lv. {lv}</b></a></td>'
                f'<td align="center">{len(ps)}</td></tr>'
            )
        out += [
            "</tbody>",
            "</table>",
            f'<p align="center"><b>Total: {lang_total} Problems</b></p>',
            "<br>",
        ]
    out.append('<p align="center"><a href="REVIEW_INDEX.md"> 🍀 리뷰가 있는 문제 모아보기</a></p>')
    return "\n".join(out)


def render_review_index(data) -> str:
    rows = [
        (label.split()[-1], lv, p, review)
        for label, _, levels in data
        for lv, ps in levels.items()
        for p in ps
        for review in p["reviews"]
    ]
    out = [
        "# 문제 풀이 리뷰 인덱스",
        "",
        "문제 폴더의 README.md를 제외한 모든 Markdown 파일을 모은 목록입니다. 리뷰 이름을 누르면 해당 파일로 이동합니다.",
        "",
        f"총 **{len(rows)}개**의 리뷰가 있습니다.",
        "",
        "| 언어 | 레벨 | 문제 번호 | 문제 이름 | 리뷰 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for lang, lv, p, review in rows:
        title = escape_cell(p["title"])
        review_title = escape_cell(review.stem)
        out.append(f"| {lang} | {lv} | {p['id']} | {title} | [{review_title}]({link(review)}) |")
    out += [
        "",
        "> 이 파일은 GitHub Actions가 자동으로 생성합니다. 직접 수정하지 마세요.",
        "",
    ]
    return "\n".join(out)


def escape_cell(text: str) -> str:
    text = html.escape(text, quote=False)
    for char in ("\\", "|", "[", "]", "*", "_", "`", "~"):
        text = text.replace(char, "\\" + char)
    return text.replace("\r", "&#13;").replace("\n", "&#10;")


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:START -->\n).*?(<!-- {name}:END -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README.md에 <!-- {name}:START --> / <!-- {name}:END --> 마커가 없습니다.")
    return pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


def main():
    data = collect()
    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "BADGES", render_badges(data))
    text = replace_block(text, "PROGRESS", render_progress(data))
    README.write_text(text, encoding="utf-8")
    REVIEW_INDEX.write_text(render_review_index(data), encoding="utf-8")
    total = sum(len(ps) for _, _, levels in data for ps in levels.values())
    print(f"README.md / REVIEW_INDEX.md 갱신 완료 ({total} problems)")


if __name__ == "__main__":
    main()
