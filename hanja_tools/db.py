"""
hanja_tools/db.py
-----------------
HanjaDB — 한자 데이터베이스 통합 접근 클래스.

모든 기능의 단일 진입점.
"""
from __future__ import annotations

import hanja as _hanja_pkg

from hanja_tools.inmyong import is_inmyong as _is_inmyong
from hanja_tools.ohaeng import get_ohaeng as _get_ohaeng
from hanja_tools.search import (
    search as _search,
    search_by_eum as _search_by_eum,
    search_by_ohaeng as _search_by_ohaeng,
    search_by_stroke as _search_by_stroke,
)
from hanja_tools.stroke import get_stroke as _get_stroke


class HanjaDB:
    """
    한자 데이터베이스 통합 접근 클래스.

    Examples
    --------
    >>> db = HanjaDB()
    >>> db.get_stroke('松')
    8
    >>> db.get_ohaeng('松')
    '金'
    >>> db.is_inmyong('松')
    True
    """

    # ------------------------------------------------------------------ #
    # 단일 한자 조회
    # ------------------------------------------------------------------ #

    def get_eum(self, char: str) -> str | None:
        """
        한자의 한글 음을 반환한다 (suminb/hanja 기반).

        Parameters
        ----------
        char : str  한자 한 글자

        Returns
        -------
        str | None  한글 음 (예: '송'). 없으면 None.
        """
        result = _hanja_pkg.translate(char, "substitution")
        # translate()는 한자가 없으면 원문자를 그대로 반환하므로 구분 필요
        if result == char and not _hanja_pkg.is_hanja(char):
            return None
        # 1글자 한자 → 1글자 음 반환
        return result if result != char else None

    def get_stroke(self, char: str) -> int | None:
        """획수를 반환한다. 데이터 없으면 None."""
        return _get_stroke(char)

    def get_ohaeng(self, char: str) -> str | None:
        """수리오행법 오행을 반환한다. 획수 데이터 없으면 None."""
        return _get_ohaeng(char)

    def is_inmyong(self, char: str) -> bool:
        """인명용 한자 여부를 반환한다."""
        return _is_inmyong(char)

    def info(self, char: str) -> dict:
        """
        한자의 모든 정보를 딕셔너리로 반환한다.

        Returns
        -------
        dict
            {'char': str, 'eum': str|None, 'stroke': int|None,
             'ohaeng': str|None, 'inmyong': bool}

        Examples
        --------
        >>> db = HanjaDB()
        >>> db.info('松')
        {'char': '松', 'eum': '송', 'stroke': 8, 'ohaeng': '金', 'inmyong': True}
        """
        return {
            "char": char,
            "eum": self.get_eum(char),
            "stroke": self.get_stroke(char),
            "ohaeng": self.get_ohaeng(char),
            "inmyong": self.is_inmyong(char),
        }

    # ------------------------------------------------------------------ #
    # 검색
    # ------------------------------------------------------------------ #

    def search_by_eum(self, eum: str) -> list[str]:
        """음으로 한자를 검색한다."""
        return _search_by_eum(eum)

    def search_by_stroke(self, stroke: int) -> list[str]:
        """획수로 한자를 검색한다."""
        return _search_by_stroke(stroke)

    def search_by_ohaeng(self, ohaeng: str) -> list[str]:
        """오행으로 한자를 검색한다."""
        return _search_by_ohaeng(ohaeng)

    def search(
        self,
        eum: str | None = None,
        stroke: int | None = None,
        ohaeng: str | None = None,
        inmyong: bool | None = None,
    ) -> list[str]:
        """
        복합 조건 AND 검색.

        Parameters
        ----------
        eum     : 음 필터
        stroke  : 획수 필터
        ohaeng  : 오행 필터
        inmyong : True=인명용만, False=비인명용만, None=전체

        Returns
        -------
        list[str]  정렬된 한자 목록

        Examples
        --------
        >>> db = HanjaDB()
        >>> db.search(eum='송', inmyong=True)
        ['松', ...]
        """
        return _search(eum=eum, stroke=stroke, ohaeng=ohaeng, inmyong=inmyong)
