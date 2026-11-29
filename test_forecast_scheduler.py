from backend.scheduler import ForecastAwareScheduler
from backend.simulator import Server

servers = [
    Server(1, 100, 3),
    Server(2, 100, 2),
    Server(3, 100, 1),
    Server(4, 100, 1)
]

servers[0].active_connections = 20
servers[1].active_connections = 10
servers[2].active_connections = 15
servers[3].active_connections = 5

scheduler = ForecastAwareScheduler()

selected = scheduler.select_server(
    servers,
    predicted_load=250,
    confidence=0.90
)

print(
    "Selected Server:",
    selected.id
)