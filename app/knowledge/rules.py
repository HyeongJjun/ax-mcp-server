import re
from pathlib import Path

RULES_DIR = Path(__file__).parents[2] / "data" / "rules"


def parse_rules(markdown: str) -> list[dict]:
    """규정 문서 하나를 조항별 조각으로 나눈다. source는 "인사 규정 제12조" 형태"""
    head, *sections = re.split(r"^## ", markdown, flags=re.MULTILINE)
    document = head.splitlines()[0].removeprefix("# ").strip()
    chunks = []
    for section in sections:
        heading, _, body = section.partition("\n")
        number, title = re.fullmatch(r"(제\d+조(?:의\d+)?)\((.+)\)", heading.strip()).groups()
        text = re.sub(r"\n{2,}", "\n", body.strip())
        chunks.append({"source": f"{document} {number}", "title": title, "text": text})
    return chunks


def load_rules() -> list[dict]:
    """data/rules의 모든 조항. README는 규정이 아니라서 뺀다"""
    paths = sorted(p for p in RULES_DIR.glob("*.md") if p.name != "README.md")
    return [chunk for path in paths for chunk in parse_rules(path.read_text(encoding="utf-8"))]
