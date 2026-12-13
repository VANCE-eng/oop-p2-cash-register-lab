## Overview
A `CashRegister` model for an e-commerce site supporting item entry,
percentage discounts, and transaction voiding, with strict discount validation.

## Features
- `add_item(item, price, quantity)` — adds to `total`, records the item
  in `items`, and appends `{"item", "price", "quantity"}` to `previous_transactions`.
- `apply_discount()` — reduces `total` by `discount` percent, pops the last
  transaction, and keeps `items` in sync. Prints
  `There is no discount to apply.` when there's no history.
- `void_last_transaction()` — reverses the last `add_item()` call. Prints
  `There is no transaction to void.` when there's no history.
- `discount` — validated as an int in `0..100`. Invalid values print
  `Not valid discount`.

## Usage
```python
from lib.cash_register import CashRegister

reg = CashRegister(discount=20)
reg.add_item("apple", 1.00, 5)   # total 5.00
reg.add_item("bread", 2.50, 2)   # total 10.00
reg.apply_discount()             # total 8.00
reg.void_last_transaction()      # total 4.00
print(reg.items)                 # ['apple']