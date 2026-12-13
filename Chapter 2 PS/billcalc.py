# Ask the user for:
# - Product name
# - Price per item
# - Quantity purchased
# Calculate and display:
# - Product name
# - Total cost
# - Cost after adding 13% VAT

pname = input("enter the product name:")
ppi = float(input("enter the price: "))
quan = int(input("Number of products?"))

cost = (ppi*quan)
vat = 0.13*cost
total = cost + vat

print("Product Name:",pname)
print("Total Cost:", cost)
print(f"Cost after adding the VAT is {total}")