# G6. ATM. atm(balance, amount) returns a message and the new balance. Reject zero or negative amounts, amounts above the balance, and amounts that are not a multiple of 500.
def atm(balance, amount):
    if amount <= 0:
        return ("Invalid amount", balance)
    if amount > balance:
        return ("Insufficient balance", balance)
    if amount % 500 != 0:
        return ("Enter a multiple of 500", balance)
    return ("Please collect your cash", balance - amount)

print(atm(10000, 3500))
print(atm(10000, 2300))
print(atm(2000, 5000))