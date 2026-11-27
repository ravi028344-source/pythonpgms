# Atoy vendor supplies three types of toys: Battery Based Toys, Key-based
#Toys, and Electrical Charging Based Toys.
product_code = int(input("Enter product code (1 for Battery, 2 for Key-based, 3 for Electrical): "))
order_amount = float(input("Enter the total order amount (Rs.): "))
discount_percentage = 0
if product_code == 1:
    if order_amount > 1000:
        discount_percentage = 10
elif product_code == 2:
    if order_amount > 100:
        discount_percentage = 5
elif product_code == 3:
    if order_amount > 500:
        discount_percentage = 10
else:
    print("Invalid product code! Please enter 1, 2, or 3.")
    
discount_amount = (discount_percentage / 100) * order_amount
net_amount = order_amount - discount_amount
if product_code in [1, 2, 3]:
    print(f"Original Amount: Rs. {order_amount:.2f}")
    print(f"Discount Applied: {discount_percentage}% (Rs. {discount_amount:.2f})")
    print(f"Net Amount to Pay: Rs. {net_amount:.2f}")


# Transport Company charges 
distance = float(input("Enter the distance to be traveled (in kilometers): "))
if distance > 100:
    total_cost = distance * 12
    print("Total cost for traveling", distance, "kilometers is: Rs.", total_cost)
elif distance > 51 and distance <= 100:
    total_cost = distance * 10
    print("Total cost for traveling", distance, "kilometers is: Rs.", total_cost)
elif distance > 0 and distance <= 50:
    total_cost = distance * 8
    print("Total cost for traveling", distance, "kilometers is: Rs.", total_cost)
else:
    print("Invalid distance! Please enter a positive value.")