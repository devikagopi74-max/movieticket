
print("=== Movie Ticket Booking System ===")
name = input("Enter customer name: ")
ticket_type = input("Enter ticket type (Regular/VIP): ").lower()
tickets = int(input("Enter number of tickets: "))
age = int(input("Enter age: "))
if ticket_type == "vip":
    price = 250
else:
    price = 150
total_cost = price * tickets
discount = 0
if age < 12:
    discount = total_cost * 0.20   
elif age >= 60:
    discount = total_cost * 0.30  

final_amount = total_cost - discount
print("\n===== Booking Summary =====")
print("Customer Name :", name)
print("Ticket Type   :", ticket_type.capitalize())
print("No. of Tickets:", tickets)
print("Total Cost    : Rs.", total_cost)
print("Discount      : Rs.", discount)
print("Final Amount  : Rs.", final_amount)



