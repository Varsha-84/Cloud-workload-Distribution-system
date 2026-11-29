from backend.scheduler import *
from backend.simulator import *

# Create servers
servers = [
    Server(1, 100),
    Server(2, 100),
    Server(3, 100),
    Server(4, 100)
]

# Choose scheduler
scheduler = RoundRobinScheduler()

# Simulate 20 requests
result = simulate_requests(
    scheduler,
    servers,
    20
)

print("Assignments:")
print(result)

print("\nServer Status:")
for server in servers:
    print(server)