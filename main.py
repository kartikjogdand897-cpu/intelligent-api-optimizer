"""Entry point for the Intelligent API Optimizer project."""

from optimizer import choose_best_api


def main():
    latency_priority = 0.4
    cost_priority = 0.2
    accuracy_priority = 0.4

    priority_weights = {
        "latency": latency_priority,
        "cost": cost_priority,
        "accuracy": accuracy_priority,
    }

    selected_api = choose_best_api(priority_weights)

    print("Selected API:", selected_api["name"])
    print("Performance Metrics:")
    print("Latency Score:", selected_api["latency"])
    print("Cost Score:", selected_api["cost"])
    print("Accuracy Score:", selected_api["accuracy"])
    print("Overall Score:", selected_api["score"])


if __name__ == "__main__":
    main()
