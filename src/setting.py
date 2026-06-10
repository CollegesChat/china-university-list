from pathlib import Path
from tomllib import load
from typing import cast

from src.models import Config

config: Config = cast(
    Config, load(open(Path(__file__).parent.parent / 'config.toml', 'rb'))
)

