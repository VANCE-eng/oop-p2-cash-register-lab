"""
cash_register.py

Models a retail cash register supporting:
  - Adding items (with optional quantity, defaults to 1)
  - Applying a percentage discount
  - Voiding the most recent transaction
  - Validating the discount is an integer between 0 and 100
"""


class CashRegister:
    """
    A cash register that tracks items, a running total,
    a configurable discount, and a history of transactions.
    """

    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount      # runs the property setter (validates)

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
        Validate and set the discount.

        A valid discount is an int (bool rejected) between 0 and 100 inclusive.
        Invalid values print "Not valid discount" and leave the old value intact.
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
    def add_item(self, item, price, quantity=1):
        """
        Add `quantity` units of `item` at `price` each.

        `quantity` is optional and defaults to 1.

        Effects:
            - Adds price * quantity to `total`.
            - Appends the item name to `items` once per unit purchased
              (so 3 tomatoes → "tomato" appears 3 times).
            - Records an entry in `previous_transactions`.
        """
        self.total += price * quantity

        # items is a flat list of names — one entry per unit.
        for _ in range(quantity):
            self.items.append(item)

        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """
        Apply the configured discount to the current total, then consume
        the most recent transaction entry.

        Behavior:
            - If no discount is configured (discount == 0), do nothing silently.
            - If a discount is set but there's no history, print
              "There is no discount to apply."
            - Otherwise, reduce `total` by `discount` percent, pop the last
              transaction entry, and pop the corresponding item name.
        """
        # No discount configured → nothing to do, and stay silent.
        if self.discount == 0:
            return

        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total -= self.total * (self.discount / 100)
        self.previous_transactions.pop()
        if self.items:
            self.items.pop()

    def void_last_transaction(self):
        """
        Reverse the most recent transaction.

        Effects:
            - Subtracts the last transaction's contribution from `total`.
            - Pops the last transaction from `previous_transactions`.
            - Removes one matching item name from `items` per unit voided.
            - If there is no history, prints
              "There is no transaction to void."
        """
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]

        # Remove the matching number of item-name entries from `items`.
        qty = last["quantity"]
        for _ in range(qty):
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