# F1. countdown(n) prints n down to 1, then Go! . No loops. countdown(3) # Expected output: # 3 # 2 # 1 # Go!
def countdown(n):
    if n <= 0:
        print("Go!")
    else:
        print(n)
        countdown(n - 1)

countdown(3)