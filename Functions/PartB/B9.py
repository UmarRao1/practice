# B9. total_bill(prices) adds up a list of prices using a loop (don’t use sum() ).
def total_bill(prices):
    total = 0
    for price in prices:
        total += price
    return total
print(total_bill([250, 120, 80, 550]))
    