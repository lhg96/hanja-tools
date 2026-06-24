"""
scripts/build_stroke_db.py
--------------------------
Unicode Unihan Database의 kTotalStrokes 필드를 파싱해
hanja_tools/data/stroke_count.json을 생성하는 1회성 빌드 스크립트.

실행 위치: 프로젝트 루트
    python scripts/build_stroke_db.py
"""
import io
import json
import urllib.request
import zipfile
from pathlib import Path

UNIHAN_URL = "https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip"
OUTPUT = Path(__file__).parent.parent / "hanja_tools" / "data" / "stroke_count.json"


def fetch_stroke_count() -> dict[str, int]:
    print(f"Unihan.zip 다운로드 중: {UNIHAN_URL}")
    with urllib.request.urlopen(UNIHAN_URL) as response:
        data = response.read()
    print(f"다운로드 완료 ({len(data) // 1024:,} KB)")

    stroke_map: dict[str, int] = {}

    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        # kTotalStrokes 는 Unihan_IRGSources.txt 에 수록
        with zf.open("Unihan_IRGSources.txt") as f:
            for raw in f:
                line = raw.decode("utf-8").strip()
                if not line or line.startswith("#"):
                    continue
                if "\tkTotalStrokes\t" not in line:
                    continue
                parts = line.split("\t")
                # parts[0] = 'U+677E', parts[1] = 'kTotalStrokes', parts[2] = '8'
                codepoint_str = parts[0]          # 'U+677E'
                try:
                    stroke = int(parts[2])
                except (IndexError, ValueError):
                    continue
                char = chr(int(codepoint_str[2:], 16))
                stroke_map[char] = stroke

    print(f"수집 완료: {len(stroke_map):,}자")
    return stroke_map


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    stroke_map = fetch_stroke_count()
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(stroke_map, f, ensure_ascii=False, separators=(",", ":"))
    print(f"저장 완료: {OUTPUT}")


if __name__ == "__main__":
    main()
