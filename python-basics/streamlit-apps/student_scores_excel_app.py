"""
AIO2026 M01W04 - Streamlit student score app (Excel + pie chart) — 24/06/2026

Run:  streamlit run student_scores_excel_app.py
The input Excel file needs a `Score` column.
"""

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


def main() -> None:
    """Read an Excel score file, compute the mean and draw a pie chart of the grades."""
    st.title("Student score analysis")

    file = st.file_uploader("Upload an Excel file:", type=["xlsx"])
    if file is None:
        st.info("Upload an Excel file with a `Score` column.")
        return

    df = pd.read_excel(file)
    scores = df["Score"].dropna()  # take the score column, drop empty cells

    st.metric("Mean score", round(float(scores.mean()), 2))

    grades = pd.cut(scores, [0, 6.5, 8, 10], labels=["Average", "Good", "Excellent"])
    fig, ax = plt.subplots()
    grades.value_counts().plot.pie(autopct="%1.0f%%", ax=ax, ylabel="")
    st.pyplot(fig)


if __name__ == "__main__":
    main()
