from backend.utils import load_workload
from backend.simulator import (
    Server,
    simulate_workload
)
from backend.scheduler import (
    RoundRobinScheduler,
    LeastConnectionScheduler,
    WeightedLeastConnectionScheduler,
    P2CScheduler
)

workload = load_workload(
    "data/sample_workload.csv"
)

servers = [
    Server(1,100),
    Server(2,100),
    Server(3,100),
    Server(4,100)
]

scheduler = WeightedLeastConnectionScheduler()

simulate_workload(
    scheduler,
    servers,
    workload
)

for server in servers:
    print(server)