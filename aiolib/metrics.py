"""Classification metrics — course exercise M01W01 (F1-Score)."""


def _check_count(name: str, value: object) -> int:
    """Validate a count parameter: must be an int (not a bool) and non-negative."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be int")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return value


def calculate_f1_score(tp: int, fp: int, fn: int) -> float:
    """Compute the F1-Score from true positives / false positives / false negatives.

    F1 = 2 * P * R / (P + R), where P = TP/(TP+FP) and R = TP/(TP+FN).
    Returns 0.0 when it can't be computed (zero denominator or TP = 0).
    """
    _check_count("tp", tp)
    _check_count("fp", fp)
    _check_count("fn", fn)

    if tp == 0 or (tp + fp) == 0 or (tp + fn) == 0:
        return 0.0

    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    return 2 * precision * recall / (precision + recall)
