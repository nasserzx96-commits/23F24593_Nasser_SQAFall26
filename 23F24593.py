
print("Supermarket Billing System")

total = 0

while True:
    try:
        num_products = int(input("Enter number of products: "))
        if num_products < 0:
            print("Error: Number of products cannot be negative.")
        else:
            break
    except ValueError:
        print("Error: Please enter a valid number.")

for i in range(num_products):
    while True:
        try:
            price = float(input("Enter product price: "))
            if price < 0:
                print("Error: Price cannot be negative.")
            else:
                total = total + price
                break
        except ValueError:
            print("Error: Please enter a valid price.")

if total >= 50:
    discount = total * 0.10
else:
    discount = 0

final_bill = total - discount

print("Total Bill:", format(total, ".3f"), "OMR")
print("Discount:", format(discount, ".3f"), "OMR")
print("Final Bill:", format(final_bill, ".3f"), "OMR")
