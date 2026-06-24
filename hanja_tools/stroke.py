"""
hanja_tools/stroke.py
---------------------
획수(劃數) 조회 모듈.

데이터: hanja_tools/data/stroke_count.json
출처 : Unicode Unihan Database kTotalStrokes (Unicode License)
"""
import json
from functools import lru_cache
from pathlib import Path

_DATA_PATH = Path(__file__).parent / "data" / "stroke_count.json"


@lru_cache(maxsize=1)
def _load_stroke_data() -> dict[str, int]:
    """stroke_count.json을 한 번만 로드해 캐시한다."""
    with open(_DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def get_stroke(char: str) -> int | None:
    """
    한자 한 글자의 획수를 반환한다.

    Parameters
    ----------
    char : str
        한자 한 글자 (예: '松')

    Returns
    -------
    int | None
        획수 정수. 데이터에 없으면 None.

    Examples
    --------
    >>> get_stroke('松')
    8
    >>> get_stroke('山')
    3
    """
    return _load_stroke_data().get(char)
