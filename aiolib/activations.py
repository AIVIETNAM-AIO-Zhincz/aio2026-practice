"""Activation functions (course exercise M01W01).

Includes sigmoid, tanh, ReLU, Leaky ReLU, ELU, SELU, GELU, SiLU, softplus,
PReLU, Mish, hard-swish, GELU (tanh), softmax, log-softmax and a dispatcher that picks one by name.
"""

import math
from collections.abc import Callable


def sigmoid(x: float) -> float:
    """Sigmoid: 1 / (1 + e^(-x)), squashes values into (0, 1)."""
    return 1.0 / (1.0 + math.exp(-x))


def relu(x: float) -> float:
    """ReLU = max(0, x): keeps positives, clamps negatives to 0."""
    return float(x) if x > 0 else 0.0


def elu(x: float, alpha: float = 0.01) -> float:
    """ELU: x if x >= 0, else alpha * (e^x - 1)."""
    return x if x >= 0 else alpha * (math.exp(x) - 1)


def tanh(x: float) -> float:
    """Tanh: squashes values into (-1, 1), centred at 0."""
    return math.tanh(x)


def leaky_relu(x: float, alpha: float = 0.01) -> float:
    """Leaky ReLU: x if x > 0, else alpha * x (avoids dead neurons)."""
    return x if x > 0 else alpha * x


_SELU_ALPHA = 1.6732632423543772
_SELU_SCALE = 1.0507009873554805


def selu(x: float) -> float:
    """SELU: scale * ELU(x, alpha) with the self-normalising constants (Klambauer 2017)."""
    return _SELU_SCALE * (x if x > 0 else _SELU_ALPHA * (math.exp(x) - 1))


def gelu(x: float) -> float:
    """GELU: x * Phi(x), where Phi is the standard normal CDF (used in Transformers/BERT)."""
    return 0.5 * x * (1.0 + math.erf(x / math.sqrt(2.0)))


def silu(x: float) -> float:
    """SiLU/Swish: x * sigmoid(x)."""
    return x * sigmoid(x)


def softplus(x: float) -> float:
    """Softplus: ln(1 + e^x), a smooth ReLU (written to avoid overflow)."""
    return max(x, 0.0) + math.log1p(math.exp(-abs(x)))


def prelu(x: float, alpha: float = 0.25) -> float:
    """PReLU: Leaky ReLU with a learnable alpha (default 0.25, same as PyTorch)."""
    return x if x > 0 else alpha * x


def mish(x: float) -> float:
    """Mish: x * tanh(softplus(x))."""
    return x * math.tanh(softplus(x))


def hard_sigmoid(x: float) -> float:
    """Hard sigmoid: relu6(x + 3) / 6, a piecewise-linear approximation of sigmoid."""
    return min(max(x + 3.0, 0.0), 6.0) / 6.0


def hard_swish(x: float) -> float:
    """Hard swish: x * hard_sigmoid(x) (MobileNetV3)."""
    return x * hard_sigmoid(x)


def gelu_tanh(x: float) -> float:
    """GELU, tanh approximation (BERT/GPT-2)."""
    return 0.5 * x * (1.0 + math.tanh(math.sqrt(2.0 / math.pi) * (x + 0.044715 * x**3)))


def softmax(xs: list[float]) -> list[float]:
    """Softmax: e^xi / sum(e^xj) — turns a vector into a probability distribution (sums to 1)."""
    m = max(xs)  # subtract the max so exp() can't overflow
    exps = [math.exp(x - m) for x in xs]
    total = sum(exps)
    return [e / total for e in exps]


def log_softmax(xs: list[float]) -> list[float]:
    """Log-softmax: xi - log(sum(e^xj)), numerically stable (used for cross-entropy)."""
    m = max(xs)
    log_sum = m + math.log(sum(math.exp(x - m) for x in xs))
    return [x - log_sum for x in xs]


def calculate_activation_function(x: float, act_name: str) -> float | None:
    """Apply an activation by name. Returns None if act_name is unknown."""
    funcs: dict[str, Callable[[float], float]] = {
        "sigmoid": sigmoid,
        "tanh": tanh,
        "relu": relu,
        "leaky_relu": leaky_relu,
        "elu": elu,
        "selu": selu,
        "gelu": gelu,
        "silu": silu,
        "softplus": softplus,
        "prelu": prelu,
        "mish": mish,
        "hard_swish": hard_swish,
        "gelu_tanh": gelu_tanh,
    }
    func = funcs.get(act_name)
    return func(x) if func is not None else None
