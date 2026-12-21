# D5. order_summary(customer, *items, **extras) uses all three kinds of parameter.
def order_summary(customer, *items, **extras):
    print(f"Customer: {customer}")
    print(f"Items: {', '.join(items)}")
    for key, value in extras.items():
        print(f"{key} = {value}")

order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash")