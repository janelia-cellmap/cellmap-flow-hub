"""
Lambda Postprocessor - Custom post-processing via lambda expression.
"""

import numpy as np


class LambdaPostprocessor:
    """Apply custom post-processing using a lambda expression."""
    
    def __init__(self, expression="x"):
        self.expression = expression
        self._lambda = eval(f"lambda x: {expression}")
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply lambda expression."""
        return self._lambda(data.astype(np.float32))


__all__ = ['LambdaPostprocessor']
