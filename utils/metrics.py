"""Binary classification metrics for image scores or aligned pixel maps."""

import numpy as np
from numpy.typing import ArrayLike
from sklearn.metrics import precision_recall_curve, roc_auc_score


def binary_metrics(labels: ArrayLike, scores: ArrayLike) -> dict[str, float]:
    """Pool matching arrays into one evaluation set. Larger scores indicate anomalies."""
    labels = np.asarray(labels)
    scores = np.asarray(scores)
    if labels.shape != scores.shape:
        raise ValueError("Labels and scores must have the same shape.")
    if not np.array_equal(np.unique(labels), [0, 1]):
        raise ValueError("Evaluation requires both normal (0) and anomalous (1) labels.")

    labels = labels.ravel()
    scores = scores.ravel()
    precision, recall, _ = precision_recall_curve(labels, scores)
    # Recall decreases as the threshold increases.
    average_precision = -np.sum(np.diff(recall) * precision[:-1])
    # The final PR point has no corresponding threshold.
    precision, recall = precision[:-1], recall[:-1]
    denominator = precision + recall
    f1 = np.divide(
        2 * precision * recall,
        denominator,
        out=np.zeros_like(denominator),
        where=denominator > 0,
    )
    return {
        "AP": float(average_precision),
        "F1max": float(f1.max()),
        "AUROC": float(roc_auc_score(labels, scores)),
    }
