from backend.metric import (
    generate_results
)

from backend.simulator import Server

servers = [
    Server(1,100),
    Server(2,100),
    Server(3,100),
    Server(4,100)
]

servers[0].active_connections = 25
servers[1].active_connections = 24
servers[2].active_connections = 21
servers[3].active_connections = 19

result = generate_results(
    "Least Connections",
    servers
)

print(result)