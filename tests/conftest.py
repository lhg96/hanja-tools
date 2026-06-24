"""
tests/conftest.py — 공통 픽스처
"""
import pytest


@pytest.fixture(scope="session")
def db():
    from hanja_tools import HanjaDB
    return HanjaDB()
