import random
random.seed(42)


class Server:
    def __init__(self, server_id, capacity, weight=1):
        self.id = server_id
        self.capacity = capacity
        self.weight = weight
        self.active_connections = 0

    def __repr__(self):
        return (
            f"Server {self.id} "
            f"(Connections={self.active_connections})"
        )


def simulate_requests(
        scheduler,
        servers,
        total_requests):

    assignments = []

    for _ in range(total_requests):

        server = scheduler.select_server(
            servers
        )

        server.active_connections += 1

        if random.random() < 0.7:
            server.active_connections = max(
                0,
                server.active_connections - 1
            )

        assignments.append(server.id)

    return assignments


def simulate_workload(
        scheduler,
        servers,
        workload):

    for requests in workload:

        # Assign incoming requests
        for _ in range(requests):

            server = scheduler.select_server(
                servers
            )

            server.active_connections += 1

        # Simulate partial completion
        for server in servers:

            completed = random.randint(
                0,
                server.active_connections // 2
            )

            server.active_connections -= completed

    return servers


from backend.metric import (
    calculate_load_variance,
    calculate_fairness
)


def run_simulation(
        scheduler,
        servers,
        workload):

    response_times = []

    for requests in workload:

        for _ in range(requests):

            server = scheduler.select_server(
                servers
            )

            server.active_connections += 1

            response_time = (
                server.active_connections
                / server.capacity
            )

            response_times.append(
                response_time
            )

        for server in servers:

            completed = random.randint(
                0,
                server.active_connections // 2
            )

            server.active_connections -= completed

    return {
        "server_loads": [
            s.active_connections
            for s in servers
        ],
        "avg_response_time":
        (
            sum(response_times)
            / len(response_times)
            if response_times
            else 0
        ),
        "load_variance":
            calculate_load_variance(
                servers
            ),
        "fairness":
            calculate_fairness(
                servers
            )
    }