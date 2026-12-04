"""In-memory inventory reservation helper.

A ``Config`` may be injected; otherwise one is loaded from the environment.
"""

from inventory.config import Config


class InventoryService:
    def __init__(self, config: Config | None = None) -> None:
        self.config: Config = config if config is not None else Config.from_env()

    def reserve(self, sku: str, quantity: int) -> int:
        if not sku or quantity <= 0:
            return 400
        if not self.config.api_key:
            return 500
        return 200
