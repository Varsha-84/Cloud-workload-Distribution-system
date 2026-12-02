import math

from ml.confidence import (
    calculate_confidence,
    should_fallback
)

from ml.model import (
    LSTMForecaster
)


def forecast_workload(data, window=3):
    """
    Moving Average Forecast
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

    return round(
        prediction,
        2
    )


def last_value_forecast(data):
    """
    Last Value Forecast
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


def lstm_forecast(data):
    """
    LSTM Forecast
    """

    model = (
        LSTMForecaster()
    )

    model.train(data)

    prediction = (
        model.predict(data)
    )

    return round(
        prediction,
        2
    )


def compare_forecasts(data):
    """
    Compare all forecasting methods
    """

    return {

        "moving_average":
            forecast_workload(data),

        "last_value":
            last_value_forecast(data),

        "lstm":
            lstm_forecast(data)
    }


def forecast_and_decide(
        data,
        actual):
    """
    Generate team integration output.
    Uses LSTM as primary forecast.
    """

    prediction = (
        lstm_forecast(data)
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