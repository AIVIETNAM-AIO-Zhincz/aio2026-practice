"""Hàm kích hoạt (activation functions) — TA-Exercise M01W01.

Gồm sigmoid, tanh, ReLU, Leaky ReLU, ELU, SELU, GELU, SiLU, softplus, softmax
và một hàm điều phối theo tên.
"""

import math
from collections.abc import Callable


def sigmoid(x: float) -> float:
    """Sigmoid: 1 / (1 + e^(-x)), nén giá trị về khoảng (0, 1)."""
    return 1.0 / (1.0 + math.exp(-x))


def relu(x: float) -> float:
    """ReLU = max(0, x): giữ giá trị dương, ép âm về 0."""
    return float(x) if x > 0 else 0.0


def elu(x: float, alpha: float = 0.01) -> float:
    """ELU: x nếu x >= 0; alpha * (e^x - 1) nếu x < 0."""
    return x if x >= 0 else alpha * (math.exp(x) - 1)


def tanh(x: float) -> float:
    """Tanh: nén về (-1, 1), tâm tại 0."""
    return math.tanh(x)


def leaky_relu(x: float, alpha: float = 0.01) -> float:
    """Leaky ReLU: x nếu x > 0; alpha * x nếu x <= 0 (tránh neuron chết)."""
    return x if x > 0 else alpha * x


_SELU_ALPHA = 1.6732632423543772
_SELU_SCALE = 1.0507009873554805


def selu(x: float) -> float:
    """SELU: scale * ELU(x, alpha) với hằng số tự chuẩn hoá (Klambauer 2017)."""
    return _SELU_SCALE * (x if x > 0 else _SELU_ALPHA * (math.exp(x) - 1))


def gelu(x: float) -> float:
    """GELU: x * Phi(x), Phi là CDF chuẩn tắc (dùng trong Transformer/BERT)."""
    return 0.5 * x * (1.0 + math.erf(x / math.sqrt(2.0)))


def silu(x: float) -> float:
    """SiLU/Swish: x * sigmoid(x)."""
    return x * sigmoid(x)


def softplus(x: float) -> float:
    """Softplus: ln(1 + e^x), bản mượt của ReLU (viết ổn định số học)."""
    return max(x, 0.0) + math.log1p(math.exp(-abs(x)))


def softmax(xs: list[float]) -> list[float]:
    """Softmax: e^xi / sum(e^xj) — biến vector thành phân phối xác suất (tổng = 1)."""
    m = max(xs)  # trừ max để exp không tràn số
    exps = [math.exp(x - m) for x in xs]
    total = sum(exps)
    return [e / total for e in exps]


def calculate_activation_function(x: float, act_name: str) -> float | None:
    """Tính hàm kích hoạt theo tên. Trả None nếu act_name không hợp lệ."""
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
    }
    func = funcs.get(act_name)
    return func(x) if func is not None else None
