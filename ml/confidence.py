def calculate_confidence(actual, predicted):

    error = abs(actual - predicted)

    confidence = max(
        0,
        1 - (error / actual)
    )

    return round(confidence * 100, 2)


def get_confidence_status(confidence):

    if confidence < 70:
        return "LOW"

    elif confidence < 85:
        return "MEDIUM"

    else:
        return "HIGH"


def should_fallback(
        confidence,
        threshold=80):

    return confidence < threshold