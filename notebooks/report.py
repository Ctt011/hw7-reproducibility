import marimo

__generated_with = "0.23.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md("# HW7: Event Duration Analysis")
    return (mo,)


@app.cell
def _():
    import pandas as pd

    df = pd.read_csv("data/features/events.csv")
    df
    return df, pd


@app.cell
def _(df):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(df["duration_minutes"], bins=30, edgecolor="black", alpha=0.7)
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Frequency")
    ax.set_title("Distribution of Event Durations")
    fig
    return ax, fig, plt


if __name__ == "__main__":
    app.run()
