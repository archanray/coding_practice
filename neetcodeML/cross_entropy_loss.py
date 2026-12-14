import numpy as np
from numpy.typing import NDArray

class Solution:
    def binary_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: true labels (0 or 1)
        # y_pred: predicted probabilities
        # Hint: clip y_pred to [1e-7, 1 - 1e-7] to avoid log(0)
        # return round(your_answer, 4)
        OMY = 1-y_true
        y_pred = np.clip(y_pred, 1e-7, 1 - 1e-7)
        OMP = 1-y_pred
        n = len(y_pred)
        return np.round(- np.sum(y_true * np.log(y_pred) + OMY * np.log(OMP)) / n, 4)

    def categorical_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: one-hot encoded true labels (shape: n_samples x n_classes)
        # y_pred: predicted probabilities (shape: n_samples x n_classes)
        # Hint: clip y_pred to [1e-7, 1 - 1e-7] to avoid log(0)
        # return round(your_answer, 4)
        n = y_true.shape[0]
        y_pred = np.clip(y_pred, 1e-7, 1 - 1e-7)
        return np.round((-np.sum(np.sum((y_true * np.log(y_pred)), 0)) / n), 4)

q = Solution()
y_true=NDArray([1,0])
y_pred=NDArray([1,0])
print(q.binary_cross_entropy(y_true, y_pred))