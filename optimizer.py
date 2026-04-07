"""Decision engine for choosing the best simulated API."""

from api_simulator import balanced_api, cheap_api, fast_api
from metrics import calculate_score


def choose_best_api(priority_weights):
    """Evaluate all APIs and return the best API name and its metrics."""
    apis = [fast_api(), balanced_api(), cheap_api()]

    best_api = None
    best_score = float("-inf")

    for api in apis:
        score = calculate_score(
            latency=api["latency"],
            cost=api["cost"],
            accuracy=api["accuracy"],
            priority_weights=priority_weights,
        )

        if score > best_score:
            best_score = score
            best_api = {**api, "score": round(score, 2)}

    return best_api
