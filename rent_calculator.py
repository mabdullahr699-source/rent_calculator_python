# input we need from the users
# total rent
# total food
# total electricity bill
# charge per unit

rent = int(input("enter a rent of hostel/flat"))
food = int(input("enter a food you ordered"))
electricity_bill = int(input("enter a electricity_bill"))
charge_per = int(input("enter a charge per unit"))
persons = int(input("enter a persons"))

total_bill = electricity_bill * charge_per

output = (rent + food + total_bill) // persons

print("each person will pay",output)