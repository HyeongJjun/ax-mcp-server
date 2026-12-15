"""API 형식 문서를 web/openapi.json으로 내보낸다. 서버를 띄우지 않아도 된다."""

import json
from pathlib import Path

from app.api.main import app

OUT = Path(__file__).resolve().parents[2] / "web" / "openapi.json"

if __name__ == "__main__":
    text = json.dumps(app.openapi(), ensure_ascii=False, indent=2) + "\n"
    # newline="\n": Windows에서도 LF로 써야 CI(리눅스)에서 만든 파일과 똑같다
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT}")
