from __future__ import annotations

import random
import time
from dataclasses import dataclass
from typing import Optional

import cv2

from .config import BotConfig
from .input_controller import InputConfig, InputController
from .vision import ScreenCapture, load_template
from .detectors.trees import find_tree
from .detectors.inventory import is_inventory_full


@dataclass
class BotState:
    mode: str = "search_tree"  # search_tree -> chopping -> dropping
    last_action_time_s: float = 0.0


class WoodcutBot:
    def __init__(self, cfg: BotConfig) -> None:
        self.cfg = cfg
        self.screen = ScreenCapture(cfg.monitor_index)
        self.input = InputController(InputConfig(
            click_delay_range_s=cfg.click_delay_range_s,
            dry_run=cfg.dry_run,
        ))
        self.state = BotState()
        self._tree_template = None
        self._inventory_full_template = None
        if cfg.tree_template_path:
            self._tree_template = load_template(cfg.tree_template_path)
        if cfg.inventory_full_template_path:
            self._inventory_full_template = load_template(cfg.inventory_full_template_path)

    def _ensure_templates(self) -> None:
        if self._tree_template is None and self.cfg.tree_template_path:
            self._tree_template = load_template(self.cfg.tree_template_path)
        if self._inventory_full_template is None and self.cfg.inventory_full_template_path:
            self._inventory_full_template = load_template(self.cfg.inventory_full_template_path)

    def _drop_all_inventory(self) -> None:
        if self.cfg.inventory_first_slot_xy is None:
            print("Inventory grid not configured; skipping drop.")
            return
        first_x, first_y = self.cfg.inventory_first_slot_xy
        step_x, step_y = self.cfg.inventory_slot_step_xy
        for row in range(self.cfg.inventory_rows):
            for col in range(self.cfg.inventory_cols):
                x = first_x + col * step_x
                y = first_y + row * step_y
                if self.cfg.use_shift_drop:
                    self.input.shift_click(x, y)
                else:
                    self.input.move_to_and_click(x, y)
                time.sleep(0.05)

    def step(self) -> None:
        frame = self.screen.grab_bgr()
        self._ensure_templates()

        if self.state.mode == "search_tree":
            # Optional: inventory full check
            if self._inventory_full_template is not None:
                if is_inventory_full(frame, self._inventory_full_template, self.cfg.inventory_match_threshold):
                    print("Inventory full detected -> dropping")
                    self.state.mode = "dropping"
                    return
            if self._tree_template is None:
                print("No tree template configured. Waiting...")
                time.sleep(1.0)
                return
            match = find_tree(frame, self._tree_template, self.cfg.match_threshold)
            if match:
                print(f"Tree found at {match.center} score={match.score:.3f}")
                jitter_x = random.randint(-3, 3)
                jitter_y = random.randint(-3, 3)
                self.input.move_to_and_click(match.center[0] + jitter_x, match.center[1] + jitter_y)
                self.state.mode = "chopping"
                self.state.last_action_time_s = time.time()
            else:
                print("No tree found. Scanning...")
                time.sleep(random.uniform(0.3, 0.6))
            return

        if self.state.mode == "chopping":
            elapsed = time.time() - self.state.last_action_time_s
            wait_needed = random.uniform(*self.cfg.action_wait_range_s)
            if elapsed < wait_needed:
                time.sleep(0.25)
                return
            # Simplified: assume a cycle completes and we go back to search
            self.state.mode = "search_tree"
            return

        if self.state.mode == "dropping":
            self._drop_all_inventory()
            self.state.mode = "search_tree"
            time.sleep(random.uniform(0.3, 0.6))
            return

    def run(self) -> None:
        print("Bot loop starting. Press Ctrl+C to stop.")
        try:
            while True:
                self.step()
        except KeyboardInterrupt:
            print("Stopping bot.")

