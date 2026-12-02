from backend.scheduler import (
    RoundRobinScheduler,
    LeastConnectionScheduler,
    WeightedLeastConnectionScheduler,
    P2CScheduler
)

from backend.simulator import (
    Server,
    simulate_requests
)

from backend.metric import (
    calculate_load_variance,
    calculate_fairness
)

schedulers = [
    ("Round Robin", RoundRobinScheduler()),
    ("Least Connections", LeastConnectionScheduler()),
    ("Weighted Least Connections", WeightedLeastConnectionScheduler()),
    ("Power of Two Choices", P2CScheduler())
]

for name, scheduler in schedulers:

    servers = [
        Server(1, 100, 3),
        Server(2, 100, 2),
        Server(3, 100, 1),
        Server(4, 100, 1)
    ]

    servers[0].active_connections = 20
    servers[1].active_connections = 5
    servers[2].active_connections = 10
    servers[3].active_connections = 2

    simulate_requests(
        scheduler,
        servers,
        20
    )

    print("\n" + "=" * 40)
    print(name)
    print("=" * 40)

    for server in servers:
        print(server)

    # ADD THESE LINES HERE
    print(
        "Load Variance:",
        calculate_load_variance(servers)
    )

    print(
        "Fairness:",
        round(
            calculate_fairness(servers),
            4
        )
    )