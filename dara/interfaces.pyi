"""Single-image prediction and output metadata for DARA."""

from typing import Protocol, TypedDict

from numpy import float32
from numpy.typing import NDArray
from PIL.Image import Image

AnomalyMap = NDArray[float32]


class Predictor(Protocol):
    def predict(self, image: Image) -> tuple[dict[str, AnomalyMap], float]: ...


class PredictionMetadata(TypedDict):
    image_score: float
    map_shape: list[int]
    map: str
    coordinates: str
