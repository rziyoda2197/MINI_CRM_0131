clients = {}
orders = []

def add_client(client_id, name):
    clients[client_id] = name

def add_order(client_id, amount):
    if client_id not in clients:
        print("❌ Mijoz topilmadi")
        return
    orders.append({
        "client": clients[client_id],
        "amount": amount
    })

add_client(1, "Ali")
add_order(1, 250_000)

print("📋 Buyurtmalar:")
for o in orders:
    print(o)
