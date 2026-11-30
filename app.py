import streamlit as st
import pandas as pd

from backend.database import (
    initialize_database,
    get_results
)

# --------------------------
# Database Initialization
# --------------------------

initialize_database()

# --------------------------
# Page Settings
# --------------------------

st.set_page_config(
    page_title="Cloud Workload Distribution System",
    page_icon="☁️",
    layout="wide"
)

# --------------------------
# Title
# --------------------------

st.title("☁️ Forecast-Aware Cloud Workload Distribution System")

st.markdown("---")

# --------------------------
# Sidebar Controls
# --------------------------

st.sidebar.header("Simulation Controls")

selected_scheduler = st.sidebar.selectbox(
    "Choose Scheduler",
    [
        "Round Robin",
        "Least Connections",
        "Weighted Least Connections",
        "P2C",
        "Forecast-Aware"
    ]
)

forecast_enabled = st.sidebar.checkbox(
    "Enable Forecasting",
    value=False
)

total_requests = st.sidebar.slider(
    "Number of Requests",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

run_button = st.sidebar.button(
    "Run Simulation"
)

# --------------------------
# Run Button Status
# --------------------------

if run_button:

    st.success(
        f"Simulation started using {selected_scheduler}"
    )

    st.info(
        f"Forecasting: {'Enabled' if forecast_enabled else 'Disabled'}"
    )

    st.info(
        f"Total Requests: {total_requests}"
    )

# --------------------------
# Load Results
# --------------------------

results = get_results()

if results:

    df = pd.DataFrame(
        results,
        columns=[
            "ID",
            "Scheduler",
            "Forecast",
            "Response Time",
            "Fairness",
            "Variance",
            "Throughput",
            "Recovery Time"
        ]
    )

    df["Forecast"] = df["Forecast"].map(
        {
            1: "Enabled",
            0: "Disabled"
        }
    )

    st.subheader("Performance Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Avg Response Time",
            f"{df['Response Time'].mean():.2f}"
        )

    with col2:
        st.metric(
            "Avg Fairness",
            f"{df['Fairness'].mean():.3f}"
        )

    with col3:
        st.metric(
            "Avg Throughput",
            f"{df['Throughput'].mean():.2f}"
        )

    with col4:
        st.metric(
            "Avg Recovery Time",
            f"{df['Recovery Time'].mean():.2f}"
        )

    st.markdown("---")

    st.subheader("Experiment Results")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Performance Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Response Time")

        st.bar_chart(
            df.groupby(
                "Scheduler"
            )["Response Time"].mean()
        )

    with col2:
        st.write("### Fairness Index")

        st.bar_chart(
            df.groupby(
                "Scheduler"
            )["Fairness"].mean()
        )

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:
        st.write("### Throughput")

        st.bar_chart(
            df.groupby(
                "Scheduler"
            )["Throughput"].mean()
        )

    with col4:
        st.write("### Recovery Time")

        st.bar_chart(
            df.groupby(
                "Scheduler"
            )["Recovery Time"].mean()
        )

else:

    st.warning(
        "No experiment data found in the database."
    )

    st.info(
        "Run simulations and save results to view analytics."
    )