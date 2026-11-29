import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from ml.data import (
    load_workload_data,
    get_request_series
)

from ml.forecaster import (
    forecast_workload,
    last_value_forecast,
    forecast_and_decide,
    compare_forecasts
)

from ml.confidence import (
    calculate_confidence,
    get_confidence_status,
    should_fallback
)


def run_test():

    df = load_workload_data(
        "data/sample_workload.csv"
    )

    requests = get_request_series(df)

    actual = requests[-1]

    moving_avg_prediction = (
        forecast_workload(requests)
    )

    last_prediction = (
        last_value_forecast(requests)
    )

    confidence = (
        calculate_confidence(
            actual,
            moving_avg_prediction
        )
    )

    status = (
        get_confidence_status(
            confidence
        )
    )

    comparison = (
        compare_forecasts(
            requests
        )
    )

    integration_result = (
        forecast_and_decide(
            requests,
            actual
        )
    )

    print(
        "\n===== FORECAST TEST =====\n"
    )

    print(
        f"Actual Workload: {actual}"
    )

    print(
        f"Moving Average Prediction: "
        f"{moving_avg_prediction}"
    )

    print(
        f"Last Value Prediction: "
        f"{last_prediction}"
    )

    print(
        f"Confidence: "
        f"{confidence}%"
    )

    print(
        f"Confidence Status: "
        f"{status}"
    )

    if should_fallback(
            confidence):

        print(
            "Decision: Least Connections Fallback"
        )

    else:

        print(
            "Decision: Forecast Scheduler"
        )

    print(
        "\nForecast Comparison:"
    )

    print(
        comparison
    )

    print(
        "\nIntegration Result:"
    )

    print(
        integration_result
    )

    print(
        "\n=========================\n"
    )


if __name__ == "__main__":
    run_test()