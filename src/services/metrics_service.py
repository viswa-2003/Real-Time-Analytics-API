# src/services/metrics_service.py

metrics_db = []


def add_metric(metric):
    metrics_db.append(metric)


def get_summary(metric_type: str, period: str):
    """
    Computes summary for given type and period.
    Currently period logic is simple (can extend later).
    """

    filtered = [m.value for m in metrics_db if m.type == metric_type]

    if not filtered:
        return 0, 0

    total = sum(filtered)
    count = len(filtered)
    average = total / count

    return average, count