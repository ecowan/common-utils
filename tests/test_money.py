import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from common.money import Money, now_stamp


def test_money_defaults_usd():
    assert Money(cents=100).currency == "USD"


def test_stamp_is_iso():
    assert "T" in now_stamp()
