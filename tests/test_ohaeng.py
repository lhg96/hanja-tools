"""
tests/test_ohaeng.py
"""
import pytest
from hanja_tools.ohaeng import calc_ohaeng_by_stroke, get_ohaeng


class TestCalcOhaengByStroke:
    """수리오행법 계산 검증"""

    @pytest.mark.parametrize("stroke, expected", [
        (1,  "木"), (2,  "木"),
        (11, "木"), (12, "木"),
        (3,  "火"), (4,  "火"),
        (13, "火"), (14, "火"),
        (5,  "土"), (6,  "土"),
        (15, "土"), (16, "土"),
        (7,  "金"), (8,  "金"),
        (17, "金"), (18, "金"),
        (9,  "水"), (10, "水"),
        (19, "水"), (20, "水"),
        (30, "水"),  # 끝자리 0 → 水
        (38, "金"),  # 끝자리 8 → 金
        (23, "火"),  # 끝자리 3 → 火
    ])
    def test_ohaeng_table(self, stroke, expected):
        assert calc_ohaeng_by_stroke(stroke) == expected

    def test_returns_string(self):
        assert isinstance(calc_ohaeng_by_stroke(8), str)

    def test_valid_ohaeng_values(self):
        valid = {"木", "火", "土", "金", "水"}
        for s in range(1, 101):
            assert calc_ohaeng_by_stroke(s) in valid


class TestGetOhaeng:
    """한자 → 오행 조회 검증"""

    def test_song_is_geum(self):
        """松(8획) → 金"""
        assert get_ohaeng("松") == "金"

    def test_san_is_hwa(self):
        """山(3획) → 火"""
        assert get_ohaeng("山") == "火"

    def test_not_found_returns_none(self):
        assert get_ohaeng("가") is None

    @pytest.mark.parametrize("char, expected", [
        ("松", "金"),  # 8획
        ("山", "火"),  # 3획
        ("木", "火"),  # 4획
        ("日", "火"),  # 4획
    ])
    def test_known_chars(self, char, expected):
        assert get_ohaeng(char) == expected
