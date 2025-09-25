from __future__ import annotations

from typing import Optional

import numpy as np

from ..vision import MatchResult, match_template


def is_inventory_full(
    haystack_bgr: np.ndarray,
    inventory_full_template_bgr: np.ndarray,
    threshold: float,
) -> bool:
    match: Optional[MatchResult] = match_template(
        haystack_bgr, inventory_full_template_bgr, threshold
    )
    return match is not None

