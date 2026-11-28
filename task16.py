#Challenge: shop bill
price = "1250.50"
qty = "3"
subtotal = float(price) * int(qty)
print(subtotal)
service_charge = 0.10 * subtotal
print(service_charge)
total = subtotal + service_charge
print(total)
print (round(total, 2))