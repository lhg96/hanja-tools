"""
tests/test_search.py
"""
import pytest
from hanja_tools import HanjaDB
from hanja_tools.search import search, search_by_eum, search_by_stroke, search_by_ohaeng


@pytest.fixture(scope="module")
def db():
    return HanjaDB()


class TestSearchByEum:
    def test_song_contains_song(self):
        result = search_by_eum("송")
        assert "松" in result, f"'松'이 '송' 검색 결과에 없음: {result[:20]}"

    def test_returns_list(self):
        assert isinstance(search_by_eum("송"), list)

    def test_sorted(self):
        result = search_by_eum("송")
        assert result == sorted(result)

    def test_empty_for_invalid(self):
        assert search_by_eum("zzz") == []


class TestSearchByStroke:
    def test_8_stroke_contains_song(self):
        result = search_by_stroke(8)
        assert "松" in result

    def test_returns_list(self):
        assert isinstance(search_by_stroke(8), list)

    def test_nonempty_for_common_stroke(self):
        for s in [3, 4, 8, 10, 12]:
            assert len(search_by_stroke(s)) > 0, f"{s}획 결과 없음"

    def test_empty_for_zero(self):
        assert search_by_stroke(0) == []


class TestSearchByOhaeng:
    @pytest.mark.parametrize("ohaeng", ["木", "火", "土", "金", "水"])
    def test_nonempty(self, ohaeng):
        result = search_by_ohaeng(ohaeng)
        assert len(result) > 100, f"{ohaeng} 오행 결과 {len(result)}자 — 너무 적음"

    def test_geum_contains_song(self):
        assert "松" in search_by_ohaeng("金")

    def test_invalid_returns_empty(self):
        assert search_by_ohaeng("X") == []


class TestSearchCompound:
    def test_eum_and_inmyong(self):
        result = search(eum="송", inmyong=True)
        assert "松" in result
        # 결과 전체가 인명용이어야 함
        from hanja_tools.inmyong import is_inmyong
        for ch in result:
            assert is_inmyong(ch), f"{ch}가 인명용 아님"

    def test_stroke_and_ohaeng_consistent(self):
        """8획 검색 결과는 모두 金 오행이어야 한다."""
        from hanja_tools.ohaeng import get_ohaeng
        result = search(stroke=8, ohaeng="金")
        for ch in result:
            assert get_ohaeng(ch) == "金"

    def test_all_conditions(self):
        result = search(eum="송", stroke=8, ohaeng="金", inmyong=True)
        assert "松" in result

    def test_no_filter_returns_large_set(self):
        result = search()
        assert len(result) >= 27_000


class TestHanjaDBInfo:
    def test_info_structure(self, db):
        info = db.info("松")
        assert info["char"] == "松"
        assert info["stroke"] == 8
        assert info["ohaeng"] == "金"
        assert info["inmyong"] is True
        assert "eum" in info

    def test_info_returns_dict(self, db):
        assert isinstance(db.info("松"), dict)
