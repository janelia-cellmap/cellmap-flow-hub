"""
Dilate Normalizer - Morphological dilation operation.
"""

import numpy as np
from skimage.morphology import dilation, cube


class Dilate:
    """Morphological dilation using cube-shaped structuring element."""
    
    def __init__(self, size=1):
        self.size = int(size)
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply dilation to input data."""
        return dilation(data, cube(self.size)).astype(np.float32)


__all__ = ['Dilate']
