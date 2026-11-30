"""Money is kept in integer cents so totals never drift."""
from decimal import ROUND_HALF_UP, Decimal


def to_cents(amount: str) -> int:
    """Parse a price such as "12.50" or "$1,299.99" into cents."""
    cleaned = amount.strip().lstrip("$").replace(",", "")
    if not cleaned:
        raise ValueError("empty amount")
    return int((Decimal(cleaned) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def format_cents(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}${cents // 100:,}.{cents % 100:02d}"


def percent_of(cents: int, rate: Decimal) -> int:
    """rate percent of cents, rounded to the nearest cent. Half a cent rounds up, as accountants expect."""
    return int((Decimal(cents) * rate / 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
