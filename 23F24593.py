
print("Supermarket Billing System")

total = 0
num_products = int(input("Enter number of products: "))

for i in range(num_products):
    price = float(input("Enter product price: "))
    total = total + price

if total >= 50:
    discount = total * 0.10
else:
    discount = 0

final_bill = total - discount

print("Total Bill:", format(total, ".3f"), "OMR")
print("Discount:", format(discount, ".3f"), "OMR")
print("Final Bill:", format(final_bill, ".3f"), "OMR")