"""
Euclidean Distance Normalizer - EDT/SDF distance transforms.
"""

import numpy as np
from edt import edt, sdf


class EuclideanDistance:
    """Euclidean Distance Transform or Signed Distance Function with activation."""
    
    def __init__(self, anisotropy=50, black_border=True, parallel=5, 
                 type="edt", activation="tanh"):
        if type not in ["edt", "sdf"]:
            raise ValueError("type must be either 'edt' or 'sdf'")
        
        self.anisotropy = tuple((int(anisotropy), int(anisotropy), int(anisotropy)))
        self.black_border = bool(black_border)
        self.parallel = int(parallel)
        self.type = type
        self._func = edt if type == "edt" else sdf
        
        # Set activation function
        self.activation = lambda x: x  # default identity
        if activation == "tanh":
            self.activation = lambda x: np.tanh(x)
        elif activation == "relu":
            self.activation = lambda x: np.maximum(0, x)
        elif activation == "sigmoid":
            self.activation = lambda x: 1 / (1 + np.exp(-x))
        elif activation is not None:
            raise ValueError(f"Unsupported activation: {activation}")
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply distance transform with activation."""
        if not isinstance(data, np.ndarray):
            raise TypeError("Input data must be a numpy array")
        
        result = self._func(
            data.astype(np.uint8),
            anisotropy=self.anisotropy,
            black_border=self.black_border,
            parallel=self.parallel
        )
        return self.activation(result.astype(np.float32))


__all__ = ['EuclideanDistance']
