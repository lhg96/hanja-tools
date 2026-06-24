"""
scripts/build_inmyong_db.py
---------------------------
rutopio/Korean-Name-Hanja-Charset의 data-gov.csv를 파싱해
hanja_tools/data/inmyong_hanja.json을 생성하는 1회성 빌드 스크립트.

출처: https://github.com/rutopio/Korean-Name-Hanja-Charset (MIT 라이선스)
data-gov.csv: 대법원 인명용 한자 크롤링 결과

실행 위치: 프로젝트 루트
    python scripts/build_inmyong_db.py
"""
import csv
import io
import json
import urllib.request
from pathlib import Path

CSV_URL = (
    "https://raw.githubusercontent.com/rutopio/Korean-Name-Hanja-Charset"
    "/main/data-gov.csv"
)
OUTPUT = Path(__file__).parent.parent / "hanja_tools" / "data" / "inmyong_hanja.json"


def build_inmyong_set() -> list[str]:
    print(f"data-gov.csv 다운로드 중: {CSV_URL}")
    with urllib.request.urlopen(CSV_URL) as response:
        content = response.read().decode("utf-8")
    print("다운로드 완료")

    chars: set[str] = set()
    reader = csv.DictReader(io.StringIO(content))
    for row in reader:
        # 컬럼명은 실제 CSV 헤더에 따라 조정
        ch = (row.get("hanja") or row.get("character") or row.get("char") or "").strip()
        if ch and len(ch) == 1:
            chars.add(ch)

    result = sorted(chars)
    print(f"인명용 한자 {len(result):,}자 수집")
    return result


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    chars = build_inmyong_set()
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(chars, f, ensure_ascii=False, separators=(",", ":"))
    print(f"저장 완료: {OUTPUT}")


if __name__ == "__main__":
    main()
