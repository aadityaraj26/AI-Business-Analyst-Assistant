import pandas as pd
import plotly.express as px


def create_chart(df):
    """
    Automatically selects the best Plotly chart
    based on dataframe structure.
    """

    if len(df.columns) != 2:
        return None

    x = df.columns[0]
    y = df.columns[1]

    # Second column must be numeric
    if not pd.api.types.is_numeric_dtype(df[y]):
        return None

    # ---------- Date + Numeric ----------
    if "date" in x.lower():
        fig = px.line(
            df,
            x=x,
            y=y,
            markers=True,
            title=f"{y} over {x}"
        )

    # ---------- Small Categories ----------
    elif df[x].nunique() <= 6:

        fig = px.pie(
            df,
            names=x,
            values=y,
            title=f"{y} Distribution"
        )

    # ---------- Default ----------
    else:

        fig = px.bar(
            df,
            x=x,
            y=y,
            text=y,
            title=f"{y} by {x}"
        )

        fig.update_traces(
            textposition="outside"
        )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    return fig