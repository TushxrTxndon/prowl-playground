from decimal import Decimal

import pytest

from invoice import Invoice


def test_small_order_has_no_discount():
    inv = Invoice().add("Mug", 1200, 3)
    assert inv.subtotal() == 3600 and inv.discount() == 0 and inv.total() == 3600


def test_volume_discount_starts_at_exactly_500_dollars():
    inv = Invoice().add("Chair", 25000, 2)
    assert inv.discount() == 2500
    assert inv.total() == 47500


def test_tax_is_charged_after_the_discount():
    inv = Invoice(tax_rate=Decimal("8.25")).add("Desk", 60000)
    # $600.00 less the $30.00 discount is $570.00; 8.25% of that is 4702.5 cents, which rounds up
    assert inv.tax() == 4703
    assert inv.total() == 61703


def test_balance_after_partial_payment():
    inv = Invoice().add("Lamp", 4500)
    inv.pay(2000)
    assert inv.balance == 2500


def test_bad_input_is_rejected():
    with pytest.raises(ValueError):
        Invoice().add("Nothing", 100, 0)
    with pytest.raises(ValueError):
        Invoice().pay(0)


def test_refund_reduces_what_was_paid():
    inv = Invoice().add("Lamp", 4500)
    inv.pay(4500)
    inv.refund(1000)
    assert inv.balance == 1000
