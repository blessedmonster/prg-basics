price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}
for items, value in price_list.items():
    print(f'{items} : {value}')
    updatedprice = round(value * 0.9)
    print(f'updated prices {items} : {updatedprice}') 