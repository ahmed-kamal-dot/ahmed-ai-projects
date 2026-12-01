orders = [
    {
        "id": 101,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "Mouse", "quantity": 2, "price": 250}
        ]
    },
    {
        "id": 102,
        "customer": "Sara",
        "city": "Cairo",
        "items": [
            {"name": "Headphones", "quantity": 1, "price": 900}
        ]
    },
    {
        "id": 103,
        "customer": "Ahmed",
        "city": "Alexandria",
        "items": [
            {"name": "USB Cable", "quantity": 3, "price": 100}
        ]
    },
    {
        "id": 104,
        "customer": "Omar",
        "city": "Giza",
        "items": [
            {"name": "Mouse", "quantity": 1, "price": 250},
            {"name": "Monitor", "quantity": 1, "price": 3500}
        ]
    },
    {
        "id": 105,
        "customer": "Mona",
        "city": "Cairo",
        "items": [
            {"name": "Keyboard", "quantity": 1, "price": 700},
            {"name": "USB Cable", "quantity": 2, "price": 100}
        ]
    }
]

#task 1  
customers = set()
cities = set()
products = set()
for order in orders:
    customers.add(order["customer"])
    cities.add(order["city"])
    for order in order["items"]:
        products.add(order["name"])
customer_num = len(customers)        
cities_num = len(cities)
products_num = len(products)
print(f"customers : {customers}")
print(f"cities : {cities}")
print(f"products : {products}")
print(f"customer_num : {customer_num}")
print(f"cities_num : {cities_num}")
print(f"products_num : {products_num}")


#task 2



order_summary = []
for order in orders :
    details = (order["id"] , order["customer"] , order["city"])
    order_summary.append(details)
for id ,customer ,city in order_summary:
    print(f" {id}    {customer}    {city}")    


#task 3
order_prices = {}
for order in orders:
    prices = 0
    for item in order["items"]:
        prices += ( item["quantity"] * item["price"])
    order_prices[order["id"]] = prices 
total_prices = sum(order_prices.values())
print(order_prices)
print(total_prices)


#task 4
customer_spending = {}
for order in orders:
    name = order["customer"]
    price = order_prices[order["id"]]
    customer_spending[name] = customer_spending.get(name , 0) + price

print(f"customer_spending : {customer_spending}")


#task 5
vip_customers = {}
for name,total_prices in customer_spending.items():
    if total_prices > 1000 :
         vip_customers[name] = total_prices
print(f"vip_customers : {vip_customers} ")


#task 6
ranked_customers = sorted(customer_spending.items())
print("Customer Ranking:")
for  (name, total) in ranked_customers:
    print(f"name : {name} , price : {total} EGP")
