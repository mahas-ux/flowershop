# === Stage 29: Аномальные значения ===
# Project: FlowerShop
"""
flower_anomaly_detection.py

Detects anomalous values of a numeric field of a bouquet using a simple
statistical method (mean and standard deviation).

This module is self-contained and relies only on the Python standard library.
"""

from statistics import mean, pstdev


# Number of standard deviations away from the mean that a value is
# considered anomalous.
THRESHOLD = 3.0


def detect_anomalies(values, threshold=THRESHOLD):
    """Return a list of values that are anomalous according to the
    given threshold (number of standard deviations from the mean).

    The values are not modified.
    """
    if not values:
        return []

    avg = mean(values)
    if len(values) < 2:
        return []

    std_dev = pstdev(values)
    if std_dev == 0:
        return []

    return [value for value in values if abs(value - avg) > threshold * std_dev]


if __name__ == "__main__":
    prices = [120.0, 150.0, 180.0, 130.0, 160.0, 950.0, 170.0, 140.0]
    anomalies = detect_anomalies(prices)
    print("Anomalous bouquet prices:", anomalies)
