import matplotlib.pyplot as plt


def create_chart(df):
    """
    Automatically creates a chart if dataframe has
    one categorical column and one numeric column.
    """

    if len(df.columns) != 2:
        return

    plt.close("all")

    x = df.iloc[:, 0]
    y = df.iloc[:, 1]

    fig, ax = plt.subplots(figsize=(9, 5))

    bars = ax.bar(x, y)

    ax.set_title(f"{df.columns[1]} by {df.columns[0]}", fontsize=16)
    ax.set_xlabel(df.columns[0])
    ax.set_ylabel(df.columns[1])

    plt.xticks(rotation=20)

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:,.0f}",
            ha="center",
            va="bottom",
            fontsize=10,
        )

    ax.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    # Show chart without blocking terminal
    plt.show(block=False)

    # Let the window initialize
    plt.pause(0.5)