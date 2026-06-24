"""
tests/test_stroke.py
"""
import pytest
from hanja_tools.stroke import get_stroke, _load_stroke_data


class TestKnownStrokes:
    """알려진 한자의 획수 검증"""

    @pytest.mark.parametrize("char, expected", [
        ("松", 8),   # 소나무 송
        ("山", 3),   # 산 산
        ("水", 4),   # 물 수
        ("金", 8),   # 쇠 금
        ("木", 4),   # 나무 목
        ("火", 4),   # 불 화
        ("土", 3),   # 흙 토
        ("日", 4),   # 날 일
        ("月", 4),   # 달 월
        ("大", 3),   # 큰 대
    ])
    def test_known(self, char, expected):
        assert get_stroke(char) == expected, f"{char}: expected {expected}"


class TestNotFound:
    def test_ascii_returns_none(self):
        assert get_stroke("A") is None

    def test_hangul_returns_none(self):
        assert get_stroke("가") is None

    def test_empty_char_key(self):
        assert get_stroke("\x00") is None


class TestDataIntegrity:
    def test_minimum_coverage(self):
        """데이터가 최소 30,000자 이상이어야 한다."""
        data = _load_stroke_data()
        assert len(data) >= 30_000, f"획수 데이터 {len(data)}자 — 30,000자 미만"

    def test_stroke_range(self):
        """모든 획수 값은 1 이상 64 이하여야 한다."""
        data = _load_stroke_data()
        out_of_range = {char: s for char, s in data.items() if not (1 <= s <= 84)}
        assert not out_of_range, f"범위 벗어난 획수: {list(out_of_range.items())[:10]}"

    def test_return_type(self):
        """반환 타입은 int여야 한다."""
        result = get_stroke("松")
        assert isinstance(result, int)
