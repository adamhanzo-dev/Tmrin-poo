from abc import ABC, abstractmethod


class Payment(ABC):
    """Abstract parent class (requirements 1, 2, 4)."""

    def __init__(self, payer: str):
        self.payer = payer  # shared attribute

    @abstractmethod
    def pay(self, amount: float) -> None:
        """Abstract method: no implementation here."""

    def print_receipt(self, amount: float) -> None:
        """Concrete method shared by all subclasses."""
        print(f"Receipt: {self.payer} paid {amount}")


class CashPayment(Payment):
    def pay(self, amount: float) -> None:  # Overriding (requirement 3)
        print(f"Paying {amount} in cash")
        self.print_receipt(amount)


class CardPayment(Payment):
    def __init__(self, payer: str, card_number: str):
        super().__init__(payer)
        self.card_number = card_number

    def pay(self, amount: float) -> None:
        print(f"Paying {amount} by card {self.card_number}")
        self.print_receipt(amount)


class EWalletPayment(Payment):
    def __init__(self, payer: str, wallet_id: str):
        super().__init__(payer)
        self.wallet_id = wallet_id

    def pay(self, amount: float) -> None:
        print(f"Paying {amount} via e-wallet {self.wallet_id}")
        self.print_receipt(amount)


if __name__ == "__main__":
    # Requirement 1: cannot instantiate the abstract class
    try:
        Payment("Ali")
    except TypeError as e:
        print("Error:", e)
    print()

    # Requirement 5: polymorphism through a list of Payment objects
    payments: list[Payment] = [
        CashPayment("Ali"),
        CardPayment("Sara", "1234-5678"),
        EWalletPayment("Omar", "W-901"),
    ]

    for p in payments:
        p.pay(5000)  # the actual type's pay() is executed
        print()
