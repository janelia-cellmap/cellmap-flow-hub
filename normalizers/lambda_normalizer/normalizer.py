"""
Lambda Normalizer - Custom normalization via lambda expression.
"""

import numpy as np


class LambdaNormalizer:
    """Apply custom normalization using a lambda expression."""
    
    def __init__(self, expression: str):
        self.expression = expression
        self._lambda = eval(f"lambda x: {expression}")
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply lambda expression to data."""
        return self._lambda(data.astype(np.float32))


__all__ = ['LambdaNormalizer']
