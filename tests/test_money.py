from decimal import Decimal

import pytest

from invoice.money import format_cents, percent_of, to_cents


def test_to_cents_parses_common_formats():
    assert to_cents("12.50") == 1250
    assert to_cents("$1,299.99") == 129999
    assert to_cents(" 7 ") == 700


def test_to_cents_rejects_empty():
    with pytest.raises(ValueError):
        to_cents("  ")


def test_format_cents():
    assert format_cents(129999) == "$1,299.99"
    assert format_cents(-5) == "-$0.05"


def test_percent_rounds_half_a_cent_up():
    # 1% of $2.50 is 2.5 cents, which an accountant rounds up to 3
    assert percent_of(250, Decimal("1")) == 3
    assert percent_of(350, Decimal("1")) == 4
