def calculate_load_variance(servers):
    loads = [
        s.active_connections
        for s in servers
    ]

    mean = sum(loads) / len(loads)

    variance = sum(
        (x - mean) ** 2
        for x in loads
    ) / len(loads)

    return variance


def calculate_fairness(servers):

    loads = [
        s.active_connections
        for s in servers
    ]

    numerator = (
        sum(loads) ** 2
    )

    denominator = (
        len(loads) *
        sum(x * x for x in loads)
    )

    return numerator / denominator

def generate_results(
        algorithm,
        servers):

    return {
        "algorithm": algorithm,
        "server_loads": [
            s.active_connections
            for s in servers
        ],
        "load_variance":
        calculate_load_variance(
            servers
        ),
        "fairness":
        calculate_fairness(
            servers
        )
    }