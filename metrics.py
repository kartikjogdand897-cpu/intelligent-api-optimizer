"""Scoring utilities for API selection."""


def calculate_score(latency, cost, accuracy, priority_weights):
    """
    Calculate a weighted score for an API.

    Higher scores indicate better overall fit for the provided priorities.
    """
    return (
        latency * priority_weights["latency"]
        + cost * priority_weights["cost"]
        + accuracy * priority_weights["accuracy"]
    )
