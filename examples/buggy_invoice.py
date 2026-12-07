from decimal import Decimal


def total_invoices(invoices):
    total = 0
    for inv in invoices:
        total += inv["amount"] * (1 + inv["tax"])
    return round(total, 2)


def average_invoice(invoices):
    return total_invoices(invoices) / len(invoices)


def apply_discount(invoices, percent):
    for inv in invoices:
        inv["amount"] -= inv["amount"] * percent / 100
    return invoices


def format_money(value):
    return "$" + str(value)


if __name__ == "__main__":
    data = [
        {"amount": 100.10, "tax": 0.2, "currency": "USD"},
        {"amount": 50.05, "tax": 0.2, "currency": "EUR"},
    ]
    print(total_invoices(data))
    print(average_invoice(data))
    print(apply_discount(data, 10))
    print(format_money(Decimal("19.999")))
