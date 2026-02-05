# Z-Score Normalizer

Standard deviation normalization: (x - mean) / std

## Implementation

This normalizer is implemented in `cellmap_flow/norm/input_normalize.py` as the `ZScoreNormalizer` class.

## Usage

```python
from cellmap_flow.norm.input_normalize import ZScoreNormalizer
import numpy as np

# Create normalizer
normalizer = ZScoreNormalizer(mean=0.0, std=1.0)

# Apply to data
data = np.random.randn(100, 100, 100)
result = normalizer.process(data)
```

## Parameters

- `mean` (float): Mean value (default: 0.0)
- `std` (float): Standard deviation (default: 1.0)

## Use Cases

- Statistical standardization
- Prepare data for neural networks
- Remove bias and scale variance
- Gaussian normalization

## See Also

- Source: `cellmap_flow/norm/input_normalize.py:ZScoreNormalizer`
