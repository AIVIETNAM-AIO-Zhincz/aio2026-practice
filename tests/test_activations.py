import math

import pytest

from aiolib.activations import (
    calculate_activation_function,
    elu,
    gelu,
    gelu_tanh,
    hard_sigmoid,
    hard_swish,
    leaky_relu,
    log_softmax,
    mish,
    prelu,
    relu,
    selu,
    sigmoid,
    silu,
    softmax,
    softplus,
    tanh,
)


def test_sigmoid_sample():
    assert round(sigmoid(2), 2) == 0.88


def test_sigmoid_zero():
    assert sigmoid(0) == pytest.approx(0.5)


def test_relu_positive_and_negative():
    assert relu(5) == 5.0
    assert relu(-3) == 0.0
    assert relu(0) == 0.0


def test_elu_negative_sample():
    assert round(elu(-1), 2) == -0.01


def test_elu_positive_is_identity():
    assert elu(3) == 3


def test_dispatch_known_and_unknown():
    assert round(calculate_activation_function(3, "sigmoid"), 2) == 0.95
    assert calculate_activation_function(3, "foo") is None


def test_sigmoid_matches_math():
    assert sigmoid(1) == pytest.approx(1 / (1 + math.exp(-1)))


def test_softmax_sums_to_one_and_orders():
    p = softmax([1.0, 2.0, 3.0])
    assert sum(p) == pytest.approx(1.0)
    assert p[0] < p[1] < p[2]
    assert round(p[2], 3) == 0.665


def test_softmax_stable_with_large_values():
    assert softmax([1000.0, 1000.0]) == pytest.approx([0.5, 0.5])


def test_tanh_samples():
    assert tanh(0) == 0.0
    assert round(tanh(1), 3) == 0.762
    assert tanh(-2) == pytest.approx(-tanh(2))


def test_leaky_relu():
    assert leaky_relu(3) == 3
    assert leaky_relu(-2) == pytest.approx(-0.02)
    assert leaky_relu(-2, alpha=0.1) == pytest.approx(-0.2)


def test_selu():
    assert selu(1) == pytest.approx(1.0507, abs=1e-4)
    assert selu(-1) == pytest.approx(-1.1113, abs=1e-4)


def test_gelu():
    assert gelu(0) == 0.0
    assert round(gelu(1), 4) == 0.8413
    assert round(gelu(-1), 4) == -0.1587


def test_silu_and_softplus():
    assert silu(0) == 0.0
    assert round(silu(1), 4) == 0.7311
    assert softplus(0) == pytest.approx(math.log(2))
    assert softplus(1000) == pytest.approx(1000)  # no overflow


def test_dispatch_new_functions():
    for name in (
        "tanh",
        "leaky_relu",
        "selu",
        "gelu",
        "silu",
        "softplus",
        "prelu",
        "mish",
        "hard_swish",
        "gelu_tanh",
    ):
        assert calculate_activation_function(1.0, name) is not None


def test_prelu():
    assert prelu(2) == 2
    assert prelu(-2) == pytest.approx(-0.5)  # default alpha is 0.25
    assert prelu(-2, alpha=0.1) == pytest.approx(-0.2)


def test_mish():
    assert mish(0) == 0.0
    assert round(mish(1), 4) == 0.8651


def test_hard_sigmoid_and_hard_swish():
    assert hard_sigmoid(-5) == 0.0
    assert hard_sigmoid(5) == 1.0
    assert hard_sigmoid(0) == pytest.approx(0.5)
    assert hard_swish(0) == 0.0
    assert hard_swish(1) == pytest.approx(1 * (1 / 6 + 0.5))


def test_gelu_tanh_close_to_gelu():
    for x in (-2.0, -0.5, 0.0, 1.0, 3.0):
        assert gelu_tanh(x) == pytest.approx(gelu(x), abs=1e-2)


def test_log_softmax():
    xs = [1.0, 2.0, 3.0]
    assert [math.exp(v) for v in log_softmax(xs)] == pytest.approx(softmax(xs))
    assert log_softmax([1000.0, 1000.0]) == pytest.approx([-math.log(2)] * 2)  # numerically stable
