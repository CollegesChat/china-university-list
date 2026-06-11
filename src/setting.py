from pathlib import Path
from tomllib import load
from typing import cast

from loguru import logger

from src.models import Config

config: Config = cast(
    Config, load(open(Path(__file__).parent.parent / 'config.toml', 'rb'))
)

logger.debug(f'config: {config}')