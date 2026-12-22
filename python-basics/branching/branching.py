"""
AIO2026 M01W01 - Basic Python (Branching) — 03/06/2026
Variables, functions, if-elif-else branching; a ReLU example.
"""


def relu(x: float) -> float:
    """Rectified Linear Unit: keep positive values, clamp negatives to 0."""
    result = 0.0
    if x > 0:
        result = x
    return result


def classify(score: float) -> str:
    """Grade a score with if-elif-else."""
    if score >= 8:
        return "Excellent"
    elif score >= 6.5:
        return "Good"
    elif score >= 5:
        return "Average"
    else:
        return "Poor"


if __name__ == "__main__":
    data = [1, 5, -4, 3, -2]
    print("ReLU:", [relu(x) for x in data])  # [1, 5, 0.0, 3, 0.0]
    print(classify(7.0))  # Good
