"""
tests/test_inmyong.py
"""
import pytest
from hanja_tools.inmyong import is_inmyong, get_inmyong_chars


class TestIsInmyong:
    def test_song_is_inmyong(self):
        """松은 인명용 한자여야 한다."""
        assert is_inmyong("松") is True

    def test_hangul_is_not_inmyong(self):
        assert is_inmyong("가") is False

    def test_ascii_is_not_inmyong(self):
        assert is_inmyong("A") is False

    def test_returns_bool(self):
        assert isinstance(is_inmyong("松"), bool)

    @pytest.mark.parametrize("char", ["松", "山", "金", "水", "木", "火"])
    def test_common_hanja_are_inmyong(self, char):
        """자주 쓰이는 한자들은 인명용에 포함되어야 한다."""
        assert is_inmyong(char) is True


class TestGetInmyongChars:
    def test_minimum_count(self):
        """인명용 한자는 9,000자 이상이어야 한다."""
        chars = get_inmyong_chars()
        assert len(chars) >= 9_000, f"인명용 한자 {len(chars)}자 — 9,000자 미만"

    def test_returns_list(self):
        assert isinstance(get_inmyong_chars(), list)

    def test_sorted(self):
        chars = get_inmyong_chars()
        assert chars == sorted(chars)

    def test_no_duplicates(self):
        chars = get_inmyong_chars()
        assert len(chars) == len(set(chars))

    def test_all_single_char(self):
        """모든 항목은 한 글자여야 한다."""
        for ch in get_inmyong_chars():
            assert len(ch) == 1, f"한 글자 아님: {ch!r}"
