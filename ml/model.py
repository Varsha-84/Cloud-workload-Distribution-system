import numpy as np

import tensorflow as tf

Sequential = tf.keras.Sequential
LSTM = tf.keras.layers.LSTM
Dense = tf.keras.layers.Dense

class LSTMForecaster:

    def __init__(self):

        self.model = Sequential()

        self.model.add(
            LSTM(
                50,
                activation="relu",
                input_shape=(3, 1)
            )
        )

        self.model.add(
            Dense(1)
        )

        self.model.compile(
            optimizer="adam",
            loss="mse"
        )

    def prepare_data(
            self,
            workload):

        X = []
        y = []

        for i in range(
                len(workload) - 3):

            X.append(
                workload[i:i+3]
            )

            y.append(
                workload[i+3]
            )

        X = np.array(X)
        y = np.array(y)

        X = X.reshape(
            X.shape[0],
            X.shape[1],
            1
        )

        return X, y

    def train(
            self,
            workload):

        X, y = self.prepare_data(
            workload
        )

        self.model.fit(
            X,
            y,
            epochs=50,
            verbose=0
        )

    def predict(
            self,
            workload):

        sequence = np.array(
            workload[-3:]
        )

        sequence = sequence.reshape(
            1, 3, 1
        )

        prediction = (
            self.model.predict(
                sequence,
                verbose=0
            )
        )

        return round(
            float(prediction[0][0]),
            2
        )