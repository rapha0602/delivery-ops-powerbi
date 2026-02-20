import random
import csv
from datetime import datetime, timedelta

random.seed(42)

N_ORDERS = 20000
N_CUSTOMERS = 2500
N_DRIVERS = 220
N_REGIONS = 25

start = datetime(2025, 10, 1)
end = datetime(2026, 2, 20)

regions = []
for i in range(N_REGIONS):
    regions.append({
        "region_id": i+1,
        "region_name": f"Região {i+1}",
        "city": random.choice(["Belo Horizonte", "Contagem", "Betim", "Nova Lima"]),
        "state": "MG",
        "base_km_factor": round(random.uniform(0.8, 1.6), 2),
        "traffic_factor": round(random.uniform(0.9, 1.8), 2),
    })

customers = []
for i in range(N_CUSTOMERS):
    created = start - timedelta(days=random.randint(0, 120))
    customers.append({
        "customer_id": i+1,
        "signup_date": created.date().isoformat(),
        "segment": random.choice(["Novo", "Recorrente", "VIP"]),
    })

drivers = []
for i in range(N_DRIVERS):
    drivers.append({
        "driver_id": i+1,
        "driver_type": random.choice(["CLT", "Parceiro"]),
        "vehicle": random.choice(["Moto", "Carro", "Bike"]),
        "shift": random.choice(["Manhã", "Tarde", "Noite"]),
    })

def rand_dt(a, b):
    delta = int((b - a).total_seconds())
    return a + timedelta(seconds=random.randint(0, delta))

def delay_reason(prep_min, travel_min, traffic_mult):
    if traffic_mult > 1.5 and travel_min > 15:
        return "Trânsito"
    if prep_min > 25:
        return "Preparo"
    if travel_min > 25:
        return "Distância"
    return random.choice(["Normal", "Normal", "Normal", "Chuva"])

def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

orders = []
order_id = 1
while order_id <= N_ORDERS:
    odt = rand_dt(start, end)
    region = random.choice(regions)
    cust = random.choice(customers)
    drv = random.choice(drivers)

    channel = random.choice(["App", "Web", "Telefone"])
    payment = random.choice(["Crédito", "Débito", "Pix", "Dinheiro"])
    category = random.choice(["Pizza", "Burger", "Japonesa", "Mercado", "Farmácia"])
    base_value = {
        "Pizza": random.uniform(35, 120),
        "Burger": random.uniform(25, 90),
        "Japonesa": random.uniform(50, 180),
        "Mercado": random.uniform(30, 220),
        "Farmácia": random.uniform(20, 160),
    }[category]
    value = round(base_value * random.uniform(0.85, 1.2), 2)

    km = round(random.uniform(1.0, 12.0) * region["base_km_factor"], 2)

    # tempos (min)
    prep = max(5, random.gauss(18, 6))
    travel = max(4, random.gauss(14, 7)) * (km / 4.5)
    traffic_mult = region["traffic_factor"] * random.uniform(0.85, 1.2)

    travel *= traffic_mult
    promised = max(20, random.gauss(35, 8))  # SLA prometido
    actual = prep + travel + random.gauss(0, 3)

    actual = max(10, actual)
    promised = max(15, promised)

    on_time = 1 if actual <= promised else 0
    late_min = max(0, actual - promised)

    reason = delay_reason(prep, travel, traffic_mult) if on_time == 0 else "Normal"

    orders.append({
        "order_id": order_id,
        "order_datetime": odt.isoformat(sep=" "),
        "date": odt.date().isoformat(),
        "hour": odt.hour,
        "weekday": odt.strftime("%A"),
        "region_id": region["region_id"],
        "customer_id": cust["customer_id"],
        "driver_id": drv["driver_id"],
        "channel": channel,
        "payment": payment,
        "category": category,
        "order_value": value,
        "distance_km": km,
        "promised_min": round(promised, 1),
        "actual_min": round(actual, 1),
        "late_min": round(late_min, 1),
        "on_time": on_time,
        "delay_reason": reason
    })
    order_id += 1

write_csv("data/regions.csv", regions, list(regions[0].keys()))
write_csv("data/customers.csv", customers, list(customers[0].keys()))
write_csv("data/drivers.csv", drivers, list(drivers[0].keys()))
write_csv("data/orders.csv", orders, list(orders[0].keys()))

print("OK! CSVs gerados em ./data")
