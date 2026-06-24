"""
hanja_tools — Korean Hanja utilities

Public API:
    HanjaDB  : unified access class
    get_stroke, calc_ohaeng_by_stroke : convenience re-exports
"""

from hanja_tools.db import HanjaDB
from hanja_tools.stroke import get_stroke
from hanja_tools.ohaeng import calc_ohaeng_by_stroke, get_ohaeng
from hanja_tools.inmyong import is_inmyong

__all__ = [
    "HanjaDB",
    "get_stroke",
    "calc_ohaeng_by_stroke",
    "get_ohaeng",
    "is_inmyong",
]
