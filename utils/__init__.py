"""Utilities for working with inspection images and anomaly scores."""

import random

import numpy as np


def set_seed(seed: int) -> None:
    """Seed the Python and NumPy global random number generators."""
    np.random.seed(seed)
    random.seed(seed)
