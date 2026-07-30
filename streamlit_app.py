import sys
from pathlib import Path

import streamlit as st

# ============================================
# Backend Imports
# ============================================

sys.path.append(str(Path(__file__).parent / "backend"))

from database import run_query
from dashboard import get_dashboard_metrics
from sql_generator import generate_sql
from insights import generate_insights
from chart_generator import create_chart

# ============================================
# Frontend Imports
# ============================================

from frontend.styles import load_css
from frontend.sidebar import render_sidebar
from frontend.components import hero_section

# ============================================
# Page Configuration
# ============================================

st.set_page_config(
    page_title="AI Business Analyst Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================
# Load UI
# ============================================

load_css()
render_sidebar()

# ============================================
# Dashboard Metrics
# ============================================

metrics = get_dashboard_metrics()

hero_section(
    metrics["total_sales"],
    metrics["total_orders"],
    metrics["total_products"],
    metrics["total_profit"],
)

# ============================================
# Introduction
# ============================================

st.info(
    "💡 Ask any business question in plain English. "
    "The assistant converts your question into SQL, "
    "executes it on the database, visualizes the results, "
    "and generates AI-powered business insights."
)

st.write("")

# ============================================
# User Input
# ============================================

question = st.text_input(
    "Business Question",
    placeholder="Example: Show sales by category",
)

analyze = st.button(
    "🚀 Analyze",
    use_container_width=True,
)

# ============================================
# Main Logic
# ============================================

if analyze:

    if not question.strip():
        st.warning("Please enter a business question.")
        st.stop()

    try:

        # =====================================
        # Generate SQL
        # =====================================

        with st.spinner("Generating SQL..."):
            sql = generate_sql(question)

        with st.expander("📝 Generated SQL", expanded=False):
            st.code(sql, language="sql")

        # =====================================
        # Execute Query
        # =====================================

        with st.spinner("Executing SQL Query..."):
            result = run_query(sql)

        st.subheader("📋 Query Result")

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True,
        )

        # =====================================
        # Download CSV
        # =====================================

        csv = result.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇ Download CSV",
            data=csv,
            file_name="query_result.csv",
            mime="text/csv",
            use_container_width=True,
        )

        st.success(
            f"✅ Returned {len(result)} row(s)."
        )

        # =====================================
        # Plotly Visualization
        # =====================================

        chart = create_chart(result)

        if chart is not None:

            st.subheader("📊 Visualization")

            st.plotly_chart(
                chart,
                use_container_width=True,
                config={
                    "displaylogo": False,
                    "responsive": True,
                },
            )

        # =====================================
        # AI Business Insights
        # =====================================

        st.subheader("🧠 AI Business Insights")

        try:

            with st.spinner("Generating AI Insights..."):
                insights = generate_insights(
                    question,
                    result,
                )

            st.success(insights)

        except Exception as e:

            st.warning(
                "AI Insights are temporarily unavailable."
            )

            with st.expander("Technical Details"):
                st.code(str(e))

    except Exception as e:

        st.error("❌ Unable to process your request.")

        with st.expander("Error Details"):
            st.code(str(e))