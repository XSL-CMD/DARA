# DARA

**Industrial anomaly localization**

DARA takes an RGB inspection image and returns an image-level anomaly score
and a spatial map highlighting potential defects.

> **Code availability**
>
> This repository provides image loading, evaluation and visualization utilities,
> along with the prediction interface. The model implementation, training code
> and trained weights remain private.

## Using the utilities

Run the examples from the repository root with Python 3.10 or later.

```bash
python -m pip install -r requirements.txt
```

The following example evaluates synthetic pixel scores and renders a heatmap.

```python
import numpy as np

from utils.metrics import binary_metrics
from utils.visualization import heatmap

labels = np.array([[0, 0, 1], [0, 1, 0]])
scores = np.array([[0.1, 0.2, 0.9], [0.7, 0.6, 0.3]])

print(binary_metrics(labels, scores))
preview = heatmap(scores)
```

Use `0` for normal samples and `1` for anomalies. The metric function pools
all entries in one call and reports AP, maximum F1 and AUROC on a 0-1 scale.
For category-level evaluation, call it separately for each category.
Heatmap colors are scaled to each map's range for display only.

| Module | Purpose |
| --- | --- |
| [ImageDataset](datasets/dataset.py) | Read a directory of images in sorted order and return each path and RGB image. |
| [Metrics](utils/metrics.py) | Evaluate binary labels and matching image or pixel scores. |
| [Visualization](utils/visualization.py) | Convert a 2D score array into an RGB heatmap. |
| [JSON I/O](utils/io.py) | Read and write prediction metadata. |
| [Random seeds](utils/__init__.py) | Set the global Python and NumPy seeds. |

## Prediction interface

The [Python type declarations](models/interfaces.pyi) describe the prediction
call and the metadata saved alongside the anomaly map.

```python
def predict(self, image: Image) -> tuple[dict[str, AnomalyMap], float]: ...
```

The first return value contains the localization map under the key `"DARA"`.
The second is the image-level anomaly score.

### Model output format

| File | Contents |
| --- | --- |
| `anomaly_map.npy` | A two-dimensional array of anomaly scores for the inspected region. |
| `prediction.json` | The image score, map dimensions, map filename, and coordinate reference. |
