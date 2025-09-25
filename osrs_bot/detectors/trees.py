from __future__ import annotations

from typing import Optional

import numpy as np

from ..vision import MatchResult, match_template


def find_tree(haystack_bgr: np.ndarray, tree_template_bgr: np.ndarray, threshold: float) -> Optional[MatchResult]:
    return match_template(haystack_bgr, tree_template_bgr, threshold)

