"""An invoice: lines, a volume discount, sales tax and payments."""
from dataclasses import dataclass, field
from decimal import Decimal

from .money import percent_of

VOLUME_DISCOUNT_FROM = 50_000  # cents: orders of $500 or more
VOLUME_DISCOUNT_RATE = Decimal("5")  # percent


@dataclass
class Line:
    description: str
    unit_cents: int
    qty: int = 1

    def __post_init__(self):
        if self.qty <= 0:
            raise ValueError("qty must be positive")
        if self.unit_cents < 0:
            raise ValueError("price must not be negative")

    @property
    def cents(self) -> int:
        return self.unit_cents * self.qty


@dataclass
class Invoice:
    tax_rate: Decimal = Decimal("0")
    lines: list[Line] = field(default_factory=list)
    paid_cents: int = 0

    def add(self, description: str, unit_cents: int, qty: int = 1) -> "Invoice":
        self.lines.append(Line(description, unit_cents, qty))
        return self

    def subtotal(self) -> int:
        return sum(line.cents for line in self.lines)

    def discount(self) -> int:
        sub = self.subtotal()
        return percent_of(sub, VOLUME_DISCOUNT_RATE) if sub > VOLUME_DISCOUNT_FROM else 0

    def tax(self) -> int:
        return percent_of(self.subtotal() - self.discount(), self.tax_rate)

    def total(self) -> int:
        return self.subtotal() - self.discount() + self.tax()

    def pay(self, cents: int) -> None:
        if cents <= 0:
            raise ValueError("payment must be positive")
        self.paid_cents += cents

    def late_fee(self, days_late: int) -> int:
        """1% of the total for each day late, up to 10%. Charged once the due date has passsed."""
        return percent_of(self.total(), Decimal(min(days_late, 10)))

    @property
    def balance(self) -> int:
        return self.total() - self.paid_cents
