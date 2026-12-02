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

from ml.model import (
    LSTMForecaster
)


def run_test():

    df = load_workload_data(
        "data/sample_workload.csv"
    )

    workload = (
        get_request_series(df)
    )

    model = (
        LSTMForecaster()
    )

    print(
        "Training LSTM..."
    )

    model.train(
        workload
    )

    prediction = (
        model.predict(
            workload
        )
    )

    print(
        "\nLSTM Prediction:",
        prediction
    )


if __name__ == "__main__":
    run_test()