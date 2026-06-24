"""
hanja_tools/search.py
---------------------
한자 검색 모듈.

역인덱스(음별·획수별·오행별)를 빌드해 빠른 검색을 지원한다.
인덱스는 최초 호출 시 1회 빌드되며 이후 캐시된다.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Iterable

import hanja as _hanja_pkg

from hanja_tools.inmyong import _load_inmyong_set
from hanja_tools.ohaeng import calc_ohaeng_by_stroke
from hanja_tools.stroke import _load_stroke_data


@lru_cache(maxsize=1)
def _build_index() -> dict:
    """
    전체 한자 데이터를 기반으로 역인덱스를 빌드한다.

    Returns
    -------
    dict with keys:
        'eum'    : dict[str, list[str]]   — 음 → 한자 목록
        'stroke' : dict[int, list[str]]   — 획수 → 한자 목록
        'ohaeng' : dict[str, list[str]]   — 오행 → 한자 목록
        'inmyong': frozenset[str]          — 인명용 한자 집합
        'eum_map': dict[str, str]          — 한자 → 음 (suminb/hanja)
    """
    stroke_data = _load_stroke_data()
    inmyong_set = _load_inmyong_set()

    # suminb/hanja 의 모듈 레벨에서 이미 로드된 hanja_table 활용
    from hanja.table import hanja_table
    eum_map: dict[str, str] = hanja_table  # {'松': '송', ...}

    eum_index: dict[str, list[str]] = {}
    stroke_index: dict[int, list[str]] = {}
    ohaeng_index: dict[str, list[str]] = {}

    all_chars = set(stroke_data.keys()) | set(eum_map.keys())

    for char in all_chars:
        # 음 인덱스
        eum = eum_map.get(char)
        if eum:
            eum_index.setdefault(eum, []).append(char)

        # 획수·오행 인덱스
        stroke = stroke_data.get(char)
        if stroke is not None:
            stroke_index.setdefault(stroke, []).append(char)
            oh = calc_ohaeng_by_stroke(stroke)
            ohaeng_index.setdefault(oh, []).append(char)

    return {
        "eum": eum_index,
        "stroke": stroke_index,
        "ohaeng": ohaeng_index,
        "inmyong": inmyong_set,
        "eum_map": eum_map,
    }


def search_by_eum(eum: str) -> list[str]:
    """음(音)으로 한자를 검색한다."""
    idx = _build_index()
    return sorted(idx["eum"].get(eum, []))


def search_by_stroke(stroke: int) -> list[str]:
    """획수로 한자를 검색한다."""
    idx = _build_index()
    return sorted(idx["stroke"].get(stroke, []))


def search_by_ohaeng(ohaeng: str) -> list[str]:
    """오행으로 한자를 검색한다."""
    idx = _build_index()
    return sorted(idx["ohaeng"].get(ohaeng, []))


def search(
    eum: str | None = None,
    stroke: int | None = None,
    ohaeng: str | None = None,
    inmyong: bool | None = None,
) -> list[str]:
    """
    복합 조건 AND 검색.

    Parameters
    ----------
    eum     : 음 필터 (예: '송')
    stroke  : 획수 필터 (예: 8)
    ohaeng  : 오행 필터 (예: '金')
    inmyong : True → 인명용만, False → 비인명용만, None → 필터 없음

    Returns
    -------
    list[str]  정렬된 한자 목록
    """
    idx = _build_index()
    candidates: set[str] | None = None

    def _intersect(chars: Iterable[str]) -> None:
        nonlocal candidates
        s = set(chars)
        candidates = s if candidates is None else candidates & s

    if eum is not None:
        _intersect(idx["eum"].get(eum, []))
    if stroke is not None:
        _intersect(idx["stroke"].get(stroke, []))
    if ohaeng is not None:
        _intersect(idx["ohaeng"].get(ohaeng, []))

    # 아무 조건도 없으면 전체 한자
    if candidates is None:
        candidates = set(idx["eum_map"].keys()) | set(_load_stroke_data().keys())

    if inmyong is True:
        candidates &= idx["inmyong"]
    elif inmyong is False:
        candidates -= idx["inmyong"]

    return sorted(candidates)
