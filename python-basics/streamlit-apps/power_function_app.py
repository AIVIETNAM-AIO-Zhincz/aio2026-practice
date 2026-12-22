"""
AIO2026 M01W04 - Streamlit power function app — 24/06/2026

Run:  streamlit run power_function_app.py
Practises a number widget (st.number_input) and a button (st.button).
"""

import streamlit as st


def power(base: float, exponent: int) -> float:
    """Compute base^exponent."""
    return base**exponent


def main() -> None:
    """Streamlit UI: enter a base and an exponent, then compute the power."""
    st.title("Power function calculator")

    base = st.number_input("Base a:", value=2.0)
    exponent = int(st.number_input("Exponent n:", value=10, step=1))

    if st.button("Calculate"):
        st.metric(f"{base} ^ {exponent}", power(base, exponent))


if __name__ == "__main__":
    main()
