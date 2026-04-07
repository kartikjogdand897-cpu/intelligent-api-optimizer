"""Simulated APIs with different latency, cost, and accuracy profiles."""


def fast_api():
    """High-speed API with higher cost and moderate accuracy."""
    return {
        "name": "fast_api",
        "latency": 9.5,
        "cost": 4.0,
        "accuracy": 7.2,
    }


def balanced_api():
    """Balanced API with solid overall performance."""
    return {
        "name": "balanced_api",
        "latency": 7.4,
        "cost": 7.0,
        "accuracy": 8.1,
    }


def cheap_api():
    """Low-cost API with slower speed and lower accuracy."""
    return {
        "name": "cheap_api",
        "latency": 5.8,
        "cost": 9.3,
        "accuracy": 6.4,
    }
