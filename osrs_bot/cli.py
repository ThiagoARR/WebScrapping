from typing import Optional

import typer
from rich import print

from .config import BotConfig
from .state_machine import WoodcutBot

app = typer.Typer(add_completion=False, help="OSRS woodcutting bot (educational)")


@app.command()
def run(
    dry_run: bool = typer.Option(True, help="No real inputs, just log actions"),
    monitor: int = typer.Option(1, help="Monitor index (1-based) for capture"),
    tree_template: Optional[str] = typer.Option(None, help="Path to tree template image"),
    inventory_template: Optional[str] = typer.Option(None, help="Path to inventory full template image"),
):
    """Run the woodcutting bot."""
    cfg = BotConfig(
        dry_run=dry_run,
        monitor_index=monitor - 1,
        tree_template_path=tree_template,
        inventory_full_template_path=inventory_template,
    )
    bot = WoodcutBot(cfg)
    print("[bold green]Starting bot[/bold green] (dry_run=%s)" % cfg.dry_run)
    bot.run()


def main():
    app()


if __name__ == "__main__":
    main()

