"""
Morton Segmentation Relabeling - Relabel based on Morton order.
"""

import numpy as np
import pymorton
import fastremap


class MortonSegmentationRelabeling:
    """Relabel segmentation based on Morton order for blockwise continuity."""
    
    def __init__(self, channel=0):
        self.channel = int(channel)
        self.num_previous_segments = 0
        self.use_exact = True
    
    def process(self, data: np.ndarray, chunk_corner=None, chunk_num_voxels=None, **kwargs) -> np.ndarray:
        """Relabel using Morton order."""
        if chunk_corner is None:
            chunk_corner = [0, 0, 0]
        if chunk_num_voxels is None:
            chunk_num_voxels = np.prod(data.shape)
        
        data = data.astype(np.uint64 if self.use_exact else np.uint16)
        to_process = data[self.channel]
        
        morton_order_number = pymorton.interleave(*chunk_corner)
        unique_increment = chunk_num_voxels * morton_order_number
        
        if not self.use_exact:
            mixed = (unique_increment * 2654435761) & 0xFFFFFFFF
            mixed ^= mixed >> 16
            unique_increment = mixed & 0xFFFF
        
        to_process[to_process > 0] += unique_increment.astype(to_process.dtype)
        data[self.channel] = to_process
        return data


__all__ = ['MortonSegmentationRelabeling']
