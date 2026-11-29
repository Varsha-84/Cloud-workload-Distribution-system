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

        import random

        server.active_connections += 1

        # simulate request completion
        if random.random() < 0.7:
            server.active_connections = max(
                0,
                server.active_connections - 1
            )

        assignments.append(server.id)

    return assignments