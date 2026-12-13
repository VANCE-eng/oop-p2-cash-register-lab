"""
cash_register.py

Models a retail cash register supporting:
  - Adding items with quantity
  - Applying a percentage discount
  - Voiding the most recent transaction
  - Validating the discount is an integer between 0 and 100
"""


class CashRegister:
    """
    A cash register that tracks items, a running total,
    a configurable discount, and a history of transactions.

    Attributes:
        discount (int): Percentage off (0-100 inclusive). Invalid values
                        are rejected and print "Not valid discount".
        total (float): Running price total of all items added.
        items (list[str]): Flat list of item names added.
        previous_transactions (list[dict]): One entry per add_item() call,
                        stored as {"item": ..., "price": ..., "quantity": ...}.
    """

    def __init__(self, discount=0):
        # Default discount is 0 if the caller supplies nothing.
        # Use the property setter so validation always runs.
        self._discount = 0
        self.discount = discount

        self.total = 0
        self.items = []
        self.previous_transactions = []

    # ------------------------------------------------------------------ #
    # Properties                                                         #
    # ------------------------------------------------------------------ #
    @property
    def discount(self):
        """Return the current discount percentage."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """
        Validate the discount before assigning it.

        A valid discount:
          - is an int (bool is explicitly rejected — True/False are ints in Python)
          - is between 0 and 100 inclusive

        Anything else prints "Not valid discount" and leaves the old value intact.
        """
        if isinstance(value, bool) or not isinstance(value, int):
            print("Not valid discount")
            return
        if value < 0 or value > 100:
            print("Not valid discount")
            return
        self._discount = value

    # ------------------------------------------------------------------ #
    # Methods                                                            #
    # ------------------------------------------------------------------ #
    def add_item(self, item, price, quantity):
        """
        Record a purchase of `quantity` units of `item` at `price` each.

        Effects:
            - Adds price * quantity to `total`.
            - Appends `item` to `items`.
            - Appends a dict with item / price / quantity to `previous_transactions`.
        """
        self.total += price * quantity
        self.items.append(item)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """
        Apply the configured discount to the current total, then consume
        the most recent transaction entry.

        Effects:
            - Reduces `total` by `discount` percent.
            - Pops the last entry from `previous_transactions`.
            - Pops the matching item name from `items` (if any).
            - If `previous_transactions` is empty, prints
              "There is no discount to apply." and does nothing.
        """
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        # Apply the percentage discount to the total.
        self.total -= self.total * (self.discount / 100)

        # The spec requires removing the last transaction entry as well.
        self.previous_transactions.pop()
        if self.items:
            self.items.pop()

    def void_last_transaction(self):
        """
        Reverse the most recent transaction.

        Effects:
            - Subtracts the last transaction's contribution from `total`.
            - Pops the last entry from `previous_transactions`.
            - Pops the matching item name from `items` (if any).
            - If `previous_transactions` is empty, prints
              "There is no transaction to void." and does nothing.
        """
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        if self.items:
            self.items.pop()

    # ------------------------------------------------------------------ #
    # Convenience                                                        #
    # ------------------------------------------------------------------ #
    def __repr__(self):
        return (
            f"CashRegister(discount={self.discount}, total={self.total}, "
            f"items={self.items}, previous_transactions={self.previous_transactions})"
        )