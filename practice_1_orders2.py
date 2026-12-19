orders = [
    {"order_id": "ORD-1", "customer": "Anil", "items":[1000], "is_vip": True},
    {"order_id": "ORD-2", "customer": "Priya", "items":[3000], "is_vip": False},
    {"order_id": "ORD-3", "customer": "Kiran", "items":[500], "is_vip": False},
    {"order_id": "ORD-4", "customer": "Meena", "items":[6000], "is_vip": True}
]

def calc_final_bill(order):
    subtotal = sum(order["items"])
    if subtotal == 0:
        return 0
    if order["is_vip"] == True:
        discount = subtotal * 0.20
        total = subtotal - discount        
        return total
    elif subtotal >= 5000:
        discount = subtotal * 0.10
        total = subtotal - discount
        return total
    else:
        return float(subtotal)
    return final_bill == round(total, 2)

for order in orders:
    final_bill = calc_final_bill(order)
    print(f"Order {order["order_id"]} for {order["customer"]} : Final Bill = {final_bill}")



        