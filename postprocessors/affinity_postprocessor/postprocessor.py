"""
Affinity Postprocessor - Watershed segmentation from affinities.
"""

import numpy as np
import mwatershed as mws
from scipy.ndimage import measurements
import fastremap
import pymorton


class AffinityPostprocessor:
    """Watershed segmentation using affinities with boundary filtering."""
    
    def __init__(self, bias=0.0, neighborhood="[[1,0,0], [0,1,0], [0,0,1], [3,0,0], [0,3,0], [0,0,3]]"):
        import ast
        self.bias = float(bias)
        self.neighborhood = ast.literal_eval(neighborhood)
        self.use_exact = True
        self.num_previous_segments = 0
    
    def process(self, data: np.ndarray, chunk_num_voxels=None, chunk_corner=None, **kwargs) -> np.ndarray:
        """Apply watershed segmentation."""
        if chunk_corner is None:
            chunk_corner = [0, 0, 0]
        if chunk_num_voxels is None:
            chunk_num_voxels = np.prod(data.shape) // len(self.neighborhood)
        
        data = data / 255.0
        n_channels = data.shape[0]
        neighborhood = self.neighborhood[:n_channels]
        
        segmentation = mws.agglom(
            data.astype(np.float64) - self.bias,
            neighborhood
        )
        
        # Filter fragments
        average_affs = np.mean(data, axis=0)
        filtered_fragments = []
        fragment_ids = fastremap.unique(segmentation[segmentation > 0])
        
        for fragment, mean in zip(
            fragment_ids, measurements.mean(average_affs, segmentation, fragment_ids)
        ):
            if mean >= self.bias:
                filtered_fragments.append(fragment)
        
        fastremap.mask_except(segmentation, filtered_fragments, in_place=True)
        fastremap.renumber(segmentation, in_place=True)
        
        unique_increment = chunk_num_voxels * pymorton.interleave(*chunk_corner)
        segmentation[segmentation > 0] += unique_increment
        segmentation = segmentation.astype(np.uint64 if self.use_exact else np.uint16)
        
        return np.expand_dims(segmentation, axis=0)


__all__ = ['AffinityPostprocessor']
