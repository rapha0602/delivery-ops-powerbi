# Medidas DAX (cola no Power BI)

Revenue = SUM(orders[order_value])
Orders = COUNTROWS(orders)
Ticket Médio = DIVIDE([Revenue], [Orders])

On-time % = AVERAGE(orders[on_time])

Atraso Médio (min) = AVERAGE(orders[late_min])

Atraso P95 (min) =
PERCENTILEX.INC(
    FILTER(orders, orders[late_min] > 0),
    orders[late_min],
    0.95
)

SLA Prometido (min) = AVERAGE(orders[promised_min])
Tempo Real (min) = AVERAGE(orders[actual_min])
