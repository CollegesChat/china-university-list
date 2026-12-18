from collections.abc import Callable
from datetime import date
from importlib import import_module
from pathlib import Path

from loguru import logger

from .models import CrawlerResult
from .setting import config

data: CrawlerResult = CrawlerResult()
for region in config['enabled']:
    module = import_module(f'src.crawler.{region}')
    get_results: Callable[[], CrawlerResult] = module.get_results
    logger.info(f'Crawling {region.upper()}...')
    data.extend(get_results())
logger.info(f'Crawled {len(data)} records.')
file = Path('output').with_suffix(f'.{config["output"]}')
is_csv = file.suffix == '.csv'

file.write_text(
    data.to_csv_text() if is_csv else data.to_json_text(),
    encoding='utf-8-sig' if is_csv else 'utf-8',
)
logger.success(f'Output to {file} successfully. Date: {date.today()}')
