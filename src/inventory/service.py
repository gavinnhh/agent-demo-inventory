"""In-memory inventory reservation helper."""

from inventory.config import Config

DEFAULT_API_KEY = "local-dev-key"


class InventoryService:
    def __init__(self, config: Config | None = None) -> None:
        self.config: Config = config if config is not None else Config(api_key=DEFAULT_API_KEY)

    def reserve(self, sku: str, quantity: int) -> int:
        if not sku or quantity <= 0:
            return 400
        if self.config is None or not self.config.api_key:
            return 500
        return 200
