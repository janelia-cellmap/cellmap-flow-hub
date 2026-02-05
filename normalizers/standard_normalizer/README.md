# Standard Normalizer

Standardization with clipping and scaling.

## Implementation

This normalizer demonstrates basic preprocessing: clipping values and scaling.

## Usage

```python
import numpy as np

# Example implementation
def standard_normalize(data, clip_min=-1.0, clip_max=1.0, bias=0.0, multiplier=1.0):
    clipped = np.clip(data, clip_min, clip_max)
    normalized = clipped * multiplier + bias
    return normalized

# Apply to data
data = np.random.rand(100, 100, 100)
result = standard_normalize(data, clip_min=0, clip_max=1)
```

## Parameters

- `clip_min` (float): Minimum clipping value
- `clip_max` (float): Maximum clipping value
- `bias` (float): Bias to add
- `multiplier` (float): Scaling multiplier

## Use Cases

- Basic data preprocessing
- Value range normalization
- Visualization preparation
- Simple scaling operations

## See Also

- See `DefaultPostprocessor` for similar scaling logic
