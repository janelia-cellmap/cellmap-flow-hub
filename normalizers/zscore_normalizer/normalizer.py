"""
Z-Score Normalizer - Standard deviation normalization.
"""

import numpy as np


class ZScoreNormalizer:
    """Standardization using z-score normalization: (x - mean) / std"""
    
    def __init__(self, mean=0.0, std=1.0):
        self.mean = float(mean)
        self.std = float(std)
    
    def process(self, data: np.ndarray) -> np.ndarray:
        """Apply z-score normalization to data."""
        return ((data - self.mean) / self.std).astype(np.float32)


__all__ = ['ZScoreNormalizer']
