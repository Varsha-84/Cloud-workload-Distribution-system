import math

from ml.confidence import (
    calculate_confidence,
    should_fallback
)


def forecast_workload(data, window=3):
    """
    Predict next workload using Moving Average.
    Ignores NaN values.
    """

    clean_data = []

    for value in data:

        if not (
            isinstance(value, float)
            and math.isnan(value)
        ):
            clean_data.append(value)

    if len(clean_data) == 0:
        return 0

    if len(clean_data) < window:
        return round(
            clean_data[-1],
            2
        )

    recent = clean_data[-window:]

    prediction = (
        sum(recent) / len(recent)
    )

    return round(prediction, 2)


def last_value_forecast(data):
    """
    Return latest valid workload value.
    """

    clean_data = []

    for value in data:

        if not (
            isinstance(value, float)
            and math.isnan(value)
        ):
            clean_data.append(value)

    if len(clean_data) == 0:
        return 0

    return round(
        clean_data[-1],
        2
    )


def compare_forecasts(data):
    """
    Compare multiple forecasting methods.
    """

    return {
        "moving_average":
            forecast_workload(data),

        "last_value":
            last_value_forecast(data)
    }


def forecast_and_decide(
        data,
        actual):
    """
    Generate forecast output
    in common project format.
    """

    prediction = (
        forecast_workload(data)
    )

    confidence_percent = (
        calculate_confidence(
            actual,
            prediction
        )
    )

    confidence = round(
        confidence_percent / 100,
        2
    )

    fallback = (
        should_fallback(
            confidence_percent
        )
    )

    return {
        "predicted_load":
            prediction,

        "confidence":
            confidence,

        "fallback":
            fallback
    }