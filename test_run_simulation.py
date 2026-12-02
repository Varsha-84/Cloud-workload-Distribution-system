from backend.utils import load_workload

from backend.scheduler import (
    LeastConnectionScheduler
)

from backend.simulator import (
    Server,
    run_simulation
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

result = run_simulation(
    LeastConnectionScheduler(),
    servers,
    workload
)

print(result)