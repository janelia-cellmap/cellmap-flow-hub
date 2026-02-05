# Euclidean Distance Normalizer

Euclidean Distance Transform (EDT) or Signed Distance Function (SDF) with optional activation functions.

## Implementation

This normalizer is implemented in `cellmap_flow/norm/input_normalize.py` as the `EuclideanDistance` class.

## Usage

```python
from cellmap_flow.norm.input_normalize import EuclideanDistance
import numpy as np

# Create normalizer with EDT and tanh activation
edt = EuclideanDistance(
    anisotropy=50,
    type="edt",
    activation="tanh"
)

# Apply to binary data
data = np.random.rand(100, 100, 100) > 0.5
result = edt.process(data)
```

## Parameters

- `anisotropy` (int): Anisotropy factor (default: 50)
- `black_border` (bool): Include black border (default: True)
- `parallel` (int): Number of parallel threads (default: 5)
- `type` (str): "edt" or "sdf" (default: "edt")
- `activation` (str): "tanh", "relu", "sigmoid", or None (default: "tanh")

## Use Cases

- Distance transforms for boundary analysis
- Segmentation preprocessing
- Feature distance computation
- Activated distance maps for neural networks

## See Also

- Source: `cellmap_flow/norm/input_normalize.py:EuclideanDistance`
- Requires: `edt` package
