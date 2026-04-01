# Task D - Café Bill

# ---------------- Task D1: Multiple Orders ----------------
customer_name = input("Enter customer name: ")

item_count = 0
subtotal = 0

while True:
    item_name = input("Enter item name (or 'done' to finish): ")

    if item_name.lower() == "done":
        break

    price = int(input("Enter price: "))
    subtotal += price
    item_count += 1

print("\nCustomer :", customer_name.upper())
print("Items :", item_count)
print("Subtotal :", subtotal, "KZT")

# ---------------- Task D2: Time-Based Discount ----------------
hour = int(input("\nEnter current hour (0-23): "))

discount_rate = 0
time_period = ""

if 6 <= hour < 12:
    discount_rate = 0.10
    time_period = "Morning discount"
elif 12 <= hour < 17:
    discount_rate = 0
    time_period = "No discount"
elif 17 <= hour < 22:
    discount_rate = 0.05
    time_period = "Evening discount"
else:
    print("\nCafe is Closed")
    discount_rate = None

if discount_rate is not None:
    discount = subtotal * discount_rate
    discounted_total = subtotal - discount
    tip = discounted_total * 0.10
    final_total = discounted_total + tip

    print("\nTime period :", time_period)
    print("Discount :", discount, "KZT")
    print("Tip (10%) :", tip, "KZT")
    print("Total :", final_total, "KZT")

# ---------------- Task D3: Name Analysis ----------------
print("\nName uppercase :", customer_name.upper())
print("Name lowercase :", customer_name.lower())
print("Name length :", len(customer_name))

if customer_name[0].upper() == 'A' or customer_name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")