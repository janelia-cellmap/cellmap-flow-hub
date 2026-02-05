# MinMax Normalizer

Clips values to a range and normalizes to [0, 1] with optional inversion.

## Implementation

This normalizer is implemented in `cellmap_flow/norm/input_normalize.py` as the `MinMaxNormalizer` class.

## Usage

```python
from cellmap_flow.norm.input_normalize import MinMaxNormalizer
import numpy as np

# Create normalizer
normalizer = MinMaxNormalizer(
    min_value=0.0,
    max_value=255.0,
    invert=False
)

# Apply to data
data = np.random.rand(100, 100, 100) * 255
result = normalizer.process(data)
```

## Parameters

- `min_value` (float): Minimum value for clipping (default: 0.0)
- `max_value` (float): Maximum value for clipping (default: 255.0)
- `invert` (bool): Invert the result (default: False)

## Use Cases

- Standardize image ranges
- Normalize 8-bit to float
- Invert grayscale images
- Scale to common ranges

## See Also

- Source: `cellmap_flow/norm/input_normalize.py:MinMaxNormalizer`
