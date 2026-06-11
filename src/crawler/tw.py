from io import BytesIO
from typing import cast

import niquests
import pandas as pd
from loguru import logger

from src.models import CrawlerResult, UniversityRecord
from src.setting import config


@logger.catch
def get_results() -> CrawlerResult:
    universities = niquests.get(config['crawler']['tw']['url']).content

    df = pd.read_csv(BytesIO(cast(bytes, universities)), skiprows=2)
    result: CrawlerResult = CrawlerResult([
        UniversityRecord('台湾', name.strip()) for name in df['學校名稱'].dropna()
    ])
    return result