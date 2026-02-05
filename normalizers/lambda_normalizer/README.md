# Lambda Normalizer

Apply custom normalization using a lambda expression.

## Implementation

This normalizer is implemented in `cellmap_flow/norm/input_normalize.py` as the `LambdaNormalizer` class.

## Usage

```python
from cellmap_flow.norm.input_normalize import LambdaNormalizer
import numpy as np

# Create normalizer with custom expression
normalizer = LambdaNormalizer(expression="np.log(x + 1)")

# Apply to data
data = np.random.rand(100, 100, 100)
result = normalizer.process(data)
```

## Parameters

- `expression` (str): Lambda expression (default: "x")
  - Available: `x`, `np.log`, `np.exp`, `np.sqrt`, `np.sin`, etc.

## Use Cases

- Custom transformations
- Logarithmic scaling
- Exponential mappings
- Domain-specific preprocessing

## Examples

```python
# Logarithmic scaling
LambdaNormalizer(expression="np.log(x + 1)")

# Power law
LambdaNormalizer(expression="np.power(x, 0.5)")

# Sigmoid-like
LambdaNormalizer(expression="1 / (1 + np.exp(-x))")
```

## See Also

- Source: `cellmap_flow/norm/input_normalize.py:LambdaNormalizer`
