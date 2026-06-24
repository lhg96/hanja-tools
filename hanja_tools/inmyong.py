"""
hanja_tools/inmyong.py
----------------------
인명용 한자(人名用 漢字) 필터 모듈.

데이터: hanja_tools/data/inmyong_hanja.json
출처 : rutopio/Korean-Name-Hanja-Charset — data-gov.csv (MIT 라이선스)
       대법원 인명용 한자 기준
"""
import json
from functools import lru_cache
from pathlib import Path

_DATA_PATH = Path(__file__).parent / "data" / "inmyong_hanja.json"


@lru_cache(maxsize=1)
def _load_inmyong_set() -> frozenset[str]:
    """inmyong_hanja.json을 한 번만 로드해 frozenset으로 캐시한다."""
    with open(_DATA_PATH, encoding="utf-8") as f:
        chars: list[str] = json.load(f)
    return frozenset(chars)


def is_inmyong(char: str) -> bool:
    """
    해당 한자가 인명용 한자 목록에 포함되는지 여부를 반환한다.

    Parameters
    ----------
    char : str
        한자 한 글자 (예: '松')

    Returns
    -------
    bool

    Examples
    --------
    >>> is_inmyong('松')
    True
    """
    return char in _load_inmyong_set()


def get_inmyong_chars() -> list[str]:
    """
    인명용 한자 전체 목록을 정렬된 리스트로 반환한다.

    Returns
    -------
    list[str]
    """
    return sorted(_load_inmyong_set())
