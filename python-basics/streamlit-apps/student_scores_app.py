"""
AIO2026 M01W04 - Streamlit student score analysis app — 24/06/2026

Run:  streamlit run student_scores_app.py
The input CSV needs 2 columns: `name`, `score`.
"""

import pandas as pd
import streamlit as st


def grade(score: float) -> str:
    """Grade by score: >= 8 Excellent, >= 6.5 Good, otherwise Average."""
    if score >= 8:
        return "Excellent"
    if score >= 6.5:
        return "Good"
    return "Average"


def main() -> None:
    """Streamlit UI: upload a score CSV -> table, chart and statistics."""
    st.title("Student score analysis")

    file = st.file_uploader("Upload a CSV file (columns: name, score):", type=["csv"])
    if file is None:
        st.info("Upload a CSV file with `name` and `score` columns.")
        return

    df = pd.read_csv(file)
    df["grade"] = df["score"].apply(grade)

    st.dataframe(df)
    st.bar_chart(df.set_index("name")["score"])

    c1, c2, c3 = st.columns(3)
    c1.metric("Students", len(df))
    c2.metric("Mean score", round(float(df["score"].mean()), 2))
    c3.metric("Highest", float(df["score"].max()))


if __name__ == "__main__":
    main()
