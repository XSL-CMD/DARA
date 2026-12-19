"""Render anomaly scores as an RGB heatmap for visual inspection."""

import numpy as np
from numpy.typing import ArrayLike
from PIL import Image


def heatmap(scores: ArrayLike) -> Image.Image:
    """Map one finite 2D score array from dark purple to yellow for display."""
    values = np.asarray(scores, dtype=float)
    if values.ndim != 2 or values.size == 0 or not np.isfinite(values).all():
        raise ValueError("Expected a nonempty 2D array of finite scores.")

    low, high = values.min(), values.max()
    if high == low:
        return Image.new("RGB", (values.shape[1], values.shape[0]), (30, 12, 62))

    palette = np.array([[30, 12, 62], [119, 34, 117], [229, 76, 77], [255, 233, 133]])
    stops = np.linspace(low, high, len(palette))
    channels = [np.interp(values, stops, channel) for channel in palette.T]
    pixels = np.stack(channels, axis=-1).round().astype(np.uint8)
    return Image.fromarray(pixels)
