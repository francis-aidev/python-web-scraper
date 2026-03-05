from dataclasses import dataclass
from typing import Dict, Any
import yaml


@dataclass
class ScrapeConfig:
    raw: Dict[str, Any]

    @staticmethod
    def load(path: str) -> "ScrapeConfig":
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return ScrapeConfig(raw=data)