"""
AIO2026 M01W04 - Streamlit factorial app — 24/06/2026

Run:  streamlit run factorial_app.py
Practises an integer input widget and keeping the logic separate from the UI.
"""

import streamlit as st


def factorial(n: int) -> int:
    """Factorial with a running-product loop."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def main() -> None:
    """UI: enter n, then compute n!."""
    st.title("Factorial calculator")

    n = int(st.number_input("Enter n:", value=5, step=1, min_value=0))
    if st.button("Calculate"):
        st.metric(f"{n}!", factorial(n))


if __name__ == "__main__":
    main()
