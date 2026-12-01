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


def calculate_average_response_time(response_times):

    if not response_times:
        return 0

    return (
        sum(response_times)
        / len(response_times)
    )


def calculate_throughput(
        total_requests,
        simulation_time):

    if simulation_time == 0:
        return 0

    return (
        total_requests
        / simulation_time
    )


def calculate_max_load(servers):

    loads = [
        s.active_connections
        for s in servers
    ]

    return max(loads)


def calculate_min_load(servers):

    loads = [
        s.active_connections
        for s in servers
    ]

    return min(loads)


def calculate_load_imbalance(servers):

    loads = [
        s.active_connections
        for s in servers
    ]

    return max(loads) - min(loads)


def calculate_recovery_time(
        load_history,
        threshold=5):

    for step, loads in enumerate(load_history):

        if (
            max(loads)
            - min(loads)
        ) <= threshold:

            return step

    return -1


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