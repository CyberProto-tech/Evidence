#print("i need evidence")
#Exercise: cal Area of Rectangle 
#shopping cart 

#length = float(input("enter your length: "))
#width = float(input("enter your width: "))
#area = length * width
#print (f"The area is: {area}")

item_name = input("what item would you like to buy?: ")
price = float(input("what is the price?: "))
quantity =  int(input("How many would you like?: "))
total = price * quantity

print(f"You have bought {quantity} x {item_name}")
print(f"Your total is {total}")