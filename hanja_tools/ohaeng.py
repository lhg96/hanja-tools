"""
hanja_tools/ohaeng.py
---------------------
오행(五行) 계산 모듈.

수리오행법: 획수 끝자리(1의 자리) 기준
    1, 2 → 木
    3, 4 → 火
    5, 6 → 土
    7, 8 → 金
    9, 0 → 水
"""
from hanja_tools.stroke import get_stroke

_OHAENG_TABLE: dict[int, str] = {
    1: "木", 2: "木",
    3: "火", 4: "火",
    5: "土", 6: "土",
    7: "金", 8: "金",
    9: "水", 0: "水",
}


def calc_ohaeng_by_stroke(stroke: int) -> str:
    """
    획수로 오행을 계산한다 (수리오행법).

    Parameters
    ----------
    stroke : int
        획수 (양의 정수)

    Returns
    -------
    str
        오행 문자열: '木' | '火' | '土' | '金' | '水'

    Examples
    --------
    >>> calc_ohaeng_by_stroke(8)
    '金'
    >>> calc_ohaeng_by_stroke(13)
    '火'
    >>> calc_ohaeng_by_stroke(10)
    '水'
    """
    last_digit = stroke % 10
    return _OHAENG_TABLE[last_digit]


def get_ohaeng(char: str) -> str | None:
    """
    한자 한 글자의 오행을 반환한다.

    Parameters
    ----------
    char : str
        한자 한 글자 (예: '松')

    Returns
    -------
    str | None
        오행 문자열. 획수 데이터가 없으면 None.

    Examples
    --------
    >>> get_ohaeng('松')
    '金'
    >>> get_ohaeng('山')
    '火'
    """
    stroke = get_stroke(char)
    if stroke is None:
        return None
    return calc_ohaeng_by_stroke(stroke)
