import streamlit as st


def hero_section(
    total_sales,
    total_orders,
    total_products,
    total_profit,
):

    st.title("📊 AI Business Analyst Assistant")

    st.caption(
        "Business Intelligence powered by Gemini AI"
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Total Sales",
        f"${total_sales:,.2f}",
    )

    col2.metric(
        "📦 Orders",
        f"{int(total_orders):,}",
    )

    col3.metric(
        "🛍 Products",
        f"{int(total_products):,}",
    )

    col4.metric(
        "📈 Profit",
        f"${total_profit:,.2f}",
    )

    st.divider()