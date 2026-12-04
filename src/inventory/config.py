import os

DEFAULT_API_KEY = "local-dev"


class Config:
    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    @classmethod
    def from_env(cls) -> "Config":
        return cls(api_key=os.environ.get("INVENTORY_API_KEY", DEFAULT_API_KEY))
