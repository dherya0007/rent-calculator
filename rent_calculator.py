#input we need from the user
#Total rent
#Total food oredered for snaking
#Electricity units spend
#charge per unit
#Persons living in room/flat
## output
#total amount you have to pay
rent=int(input("enter you flat rent: "))
food=int(input("enter the amount of food you ordered: "))
electricity_unit_spend=int(input("enter total electricity unit spend: "))
Charge_per_unit=int(input("enter the charge per unit: "))
persons=int(input("enter the no of persons living in flat: "))

total_electricity_bill = electricity_unit_spend * Charge_per_unit
output=(rent + food + total_electricity_bill )//persons

print("each person will pay: ", output)