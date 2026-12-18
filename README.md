# DARA

**Industrial anomaly localization**

DARA takes a single RGB inspection image and returns an anomaly score for
the image and a spatial map that highlights likely defects.

> **Availability**  
> This preview contains interface definitions only. The implementation and
> trained weights remain private.

## Prediction interface

The [Python type declarations](dara/interfaces.pyi) describe the prediction
call and the metadata saved alongside the anomaly map.

```python
def predict(self, image: Image) -> tuple[dict[str, AnomalyMap], float]: ...
```

The first return value contains the localization map under the key `"DARA"`.
The second is the image-level anomaly score.

## Output files

| File | Contents |
| --- | --- |
| `anomaly_map.npy` | A two-dimensional array of anomaly scores for the inspected region. |
| `prediction.json` | The image score, map dimensions, map filename, and coordinate reference. |
