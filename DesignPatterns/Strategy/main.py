class PaymentStrategy:
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} грн карткою"

class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} грн через PayPal"

class CashPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата {amount} грн готівкою"

class ShoppingCart:
    def __init__(self):
        self.items = []
        self.strategy = None

    def add_item(self, name, price):
        self.items.append((name, price))

    def total(self):
        return sum(price for _, price in self.items)

    def set_payment_strategy(self, strategy):
        self.strategy = strategy

    def checkout(self):
        if not self.strategy:
            return "Спосіб оплати не вибрано"
        amount = self.total()
        return self.strategy.pay(amount)

# demo
print("\n=== STRATEGY DEMO ===")
cart = ShoppingCart()
cart.add_item("Ноутбук", 30000)
cart.add_item("Мишка", 500)

cart.set_payment_strategy(CreditCardPayment())
print(cart.checkout())

cart.set_payment_strategy(PayPalPayment())
print(cart.checkout())

cart.set_payment_strategy(CashPayment())
print(cart.checkout())
