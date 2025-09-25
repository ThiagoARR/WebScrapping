from __future__ import annotations

import random
import time
from dataclasses import dataclass
from typing import Tuple

import pyautogui


@dataclass
class InputConfig:
    click_delay_range_s: Tuple[float, float] = (0.15, 0.35)
    dry_run: bool = True


class InputController:
    def __init__(self, cfg: InputConfig) -> None:
        self.cfg = cfg
        pyautogui.FAILSAFE = True

    def _sleep_jitter(self, base_range: Tuple[float, float]) -> None:
        duration = random.uniform(*base_range)
        time.sleep(duration)

    def move_to_and_click(self, x: int, y: int) -> None:
        if self.cfg.dry_run:
            print(f"[dry] move_click({x}, {y})")
            self._sleep_jitter(self.cfg.click_delay_range_s)
            return
        pyautogui.moveTo(x, y, duration=random.uniform(0.05, 0.15))
        pyautogui.click()
        self._sleep_jitter(self.cfg.click_delay_range_s)

    def shift_click(self, x: int, y: int) -> None:
        if self.cfg.dry_run:
            print(f"[dry] shift_click({x}, {y})")
            self._sleep_jitter(self.cfg.click_delay_range_s)
            return
        pyautogui.keyDown("shift")
        try:
            pyautogui.moveTo(x, y, duration=random.uniform(0.05, 0.15))
            pyautogui.click()
        finally:
            pyautogui.keyUp("shift")
        self._sleep_jitter(self.cfg.click_delay_range_s)

