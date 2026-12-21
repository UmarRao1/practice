# E9. From prices = [1200, 450, 3000, 800] , keep only prices above 1000 using filter() .
prices = [1200, 450, 3000, 800]
high_prices = list(filter(lambda p: p > 1000, prices))
print(high_prices)