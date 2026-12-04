import numpy as np


def calculate(numbers):
    array = np.array(numbers)

    if array.size != 9:
        raise ValueError("List must contain nine numbers.")

    array = array.reshape(3, 3)

    calculations = {
        "mean": [
            np.mean(array, axis=0).tolist(),
            np.mean(array, axis=1).tolist(),
            np.mean(array).item(),
        ],
        "variance": [
            np.var(array, axis=0).tolist(),
            np.var(array, axis=1).tolist(),
            np.var(array).item(),
        ],
        "standard deviation": [
            np.std(array, axis=0).tolist(),
            np.std(array, axis=1).tolist(),
            np.std(array).item(),
        ],
        "max": [
            np.max(array, axis=0).tolist(),
            np.max(array, axis=1).tolist(),
            np.max(array).item(),
        ],
        "min": [
            np.min(array, axis=0).tolist(),
            np.min(array, axis=1).tolist(),
            np.min(array).item(),
        ],
        "sum": [
            np.sum(array, axis=0).tolist(),
            np.sum(array, axis=1).tolist(),
            np.sum(array).item(),
        ],
    }

    return calculations