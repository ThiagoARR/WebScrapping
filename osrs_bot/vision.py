from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

import cv2
import numpy as np
from mss import mss
from PIL import Image


@dataclass
class MatchResult:
    top_left: Tuple[int, int]
    bottom_right: Tuple[int, int]
    center: Tuple[int, int]
    score: float


class ScreenCapture:
    def __init__(self, monitor_index: int = 0) -> None:
        self._sct = mss()
        monitors = self._sct.monitors
        self._monitor = monitors[monitor_index + 1 if monitor_index >= 0 else 1]

    def grab_bgr(self) -> np.ndarray:
        shot = self._sct.grab(self._monitor)
        img = Image.frombytes("RGB", shot.size, shot.rgb)
        bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        return bgr


def load_template(path: str) -> np.ndarray:
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Template not found: {path}")
    return img


def match_template(
    haystack_bgr: np.ndarray,
    needle_bgr: np.ndarray,
    threshold: float = 0.85,
) -> Optional[MatchResult]:
    res = cv2.matchTemplate(haystack_bgr, needle_bgr, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
    if max_val < threshold:
        return None
    h, w = needle_bgr.shape[:2]
    top_left = (max_loc[0], max_loc[1])
    bottom_right = (top_left[0] + w, top_left[1] + h)
    center = (top_left[0] + w // 2, top_left[1] + h // 2)
    return MatchResult(top_left, bottom_right, center, float(max_val))

