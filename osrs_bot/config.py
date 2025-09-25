from dataclasses import dataclass
from typing import Optional


@dataclass
class BotConfig:
    dry_run: bool = True
    monitor_index: int = 0
    tree_template_path: Optional[str] = None
    inventory_full_template_path: Optional[str] = None
    match_threshold: float = 0.85
    inventory_match_threshold: float = 0.9
    click_delay_range_s: tuple[float, float] = (0.15, 0.35)
    action_wait_range_s: tuple[float, float] = (2.5, 4.0)
    drop_all_after_logs: bool = True
    use_shift_drop: bool = True
    inventory_first_slot_xy: Optional[tuple[int, int]] = None  # e.g., (x, y)
    inventory_slot_step_xy: tuple[int, int] = (42, 36)
    inventory_cols: int = 4
    inventory_rows: int = 7

