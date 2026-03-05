menu ={
    'chai':10,
    'cold coffee':20,
    'hot coffee':15,
    'lassic':30,
    'thumb up':25,
    'bread':15,
    'cream roll':20,
    'chaat papdi':25,
    'samosa':20,
    'wraps':10,
    'french toast':35,
    'chees cake':40,
    'brownie':50,
    'icecream':25,
    'biscuits':25,
    'drinking water':20,
}
 
print(f"wel-come to BCS CHAI WALA")
print(f" chai: RS10\n cold coffee: RS20\n hot coffee: RS15\n lassic: RS35\n thumb up: RS25\n bread: RS15\n cream roll: RS20\n chaat papdi: RS25\n samosa: RS20\n wraps: RS10\n french toast: RS35\n chees cake: RS40\n brownie: RS50\n icecream: RS25\n biscuits: RS25\n drinking water: RS20\n")

order_total = 0
while True:
 item_1 = input("Enter the name of item you want to order = ")

 if item_1 in menu:
    order_total +=menu[item_1]
    print(f"Your item {item_1} has been added to your order")

 else:
    print(f"ordered item {item_1} is not avaiable yet")

 another_order = input("do you want to add another item order? (YES/NO) ")  


 if another_order != "yes":
    break
#     item_2 = input("Enter the name of secound item you want to order = ")
# if item_2 in menu:
#     order_total += menu[item_2]
#     print(f"item {item_2} has been added to order ")
# else:
#     print(f"ordered item {item_2} is not avaialable!")
print(f"the total amount of item to pay is {order_total} ")        