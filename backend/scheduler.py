import random

class RoundRobinScheduler:
    def __init__(self):
        self.index = 0

    def select_server(self, servers):
        server = servers[self.index]
        self.index = (self.index + 1) % len(servers)
        return server


class LeastConnectionScheduler:
    def select_server(self, servers):
        return min(
            servers,
            key=lambda s: s.active_connections
        )


class WeightedLeastConnectionScheduler:
    def select_server(self, servers):
        return min(
            servers,
            key=lambda s:
            s.active_connections / s.weight
        )


class P2CScheduler:
    def select_server(self, servers):
        s1, s2 = random.sample(servers, 2)

        return min(
            [s1, s2],
            key=lambda s:
            s.active_connections
        )

class ForecastAwareScheduler:

    def select_server(
            self,
            servers,
            predicted_load,
            confidence):

        # Low confidence
        if confidence < 0.80:

            return min(
                servers,
                key=lambda s:
                s.active_connections
            )

        # High confidence
        return min(
            servers,
            key=lambda s:
            s.active_connections / s.weight
        )