import streamlit as st
import pandas as pd

from backend.database import (
    initialize_database,
    get_results,
    save_result
)

from backend.simulator import (
    Server,
    run_simulation
)

from backend.scheduler import (
    RoundRobinScheduler,
    LeastConnectionScheduler,
    WeightedLeastConnectionScheduler,
    P2CScheduler
)

from ml.forecaster import (
    forecast_and_decide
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
        "P2C"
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
# Run Simulation
# --------------------------

if run_button:

    servers = [
        Server(1, 100),
        Server(2, 100),
        Server(3, 100),
        Server(4, 100)
    ]

    workload = [50] * (total_requests // 50)

    if selected_scheduler == "Round Robin":
        scheduler = RoundRobinScheduler()

    elif selected_scheduler == "Least Connections":
        scheduler = LeastConnectionScheduler()

    elif selected_scheduler == "Weighted Least Connections":
        scheduler = WeightedLeastConnectionScheduler()

    elif selected_scheduler == "P2C":
        scheduler = P2CScheduler()

    result = run_simulation(
        scheduler,
        servers,
        workload
    )

    forecast_result = forecast_and_decide(
        workload[:-1],
        workload[-1]
    )

    confidence_score = forecast_result["confidence"]

    fallback_triggered = forecast_result["fallback"]

    if fallback_triggered:
        actual_scheduler = "Least Connections"
    else:
        actual_scheduler = selected_scheduler

    throughput = total_requests / len(workload)

    save_result(
        selected_scheduler,
        int(forecast_enabled),

        confidence_score,
        actual_scheduler,
        str(fallback_triggered),

        result["avg_response_time"],
        result["fairness"],
        result["load_variance"],
        throughput,
        0
    )

    st.success("✅ Simulation Completed")

    st.subheader("Current Simulation Result")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Response Time",
            f"{result['avg_response_time']:.4f}"
        )

    with col2:
        st.metric(
            "Fairness",
            f"{result['fairness']:.4f}"
        )

    with col3:
        st.metric(
            "Load Variance",
            f"{result['load_variance']:.4f}"
        )

    st.markdown("---")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric(
            "Confidence Score",
            f"{confidence_score:.2f}"
        )

    with col5:
        st.metric(
            "Actual Scheduler",
            actual_scheduler
        )

    with col6:
        st.metric(
            "Fallback Triggered",
            str(fallback_triggered)
        )

    st.write("### Server Loads")

    st.bar_chart(
        pd.DataFrame(
            {
                "Load": result["server_loads"]
            }
        )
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
            "Confidence Score",
            "Actual Scheduler",
            "Fallback Triggered",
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

    st.markdown("---")

    st.subheader("Performance Summary")

    col1, col2, col3, col4, col5, col6 = st.columns(6)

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

    with col5:
        st.metric(
            "Avg Confidence",
            f"{df['Confidence Score'].mean():.2f}"
        )

    with col6:
        st.metric(
            "Fallback Count",
            len(
                df[
                    df["Fallback Triggered"] == "True"
                ]
            )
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
            df.groupby("Scheduler")[
                "Response Time"
            ].mean()
        )

    with col2:
        st.write("### Fairness")
        st.bar_chart(
            df.groupby("Scheduler")[
                "Fairness"
            ].mean()
        )

    col3, col4 = st.columns(2)

    with col3:
        st.write("### Throughput")
        st.bar_chart(
            df.groupby("Scheduler")[
                "Throughput"
            ].mean()
        )

    with col4:
        st.write("### Confidence Score")
        st.bar_chart(
            df.groupby("Scheduler")[
                "Confidence Score"
            ].mean()
        )

else:

    st.warning(
        "No experiment data found in the database."
    )

    st.info(
        "Run a simulation to generate results."
    )