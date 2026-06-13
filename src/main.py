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
    for record in get_results():
        data.append(record)
logger.info(f'Crawled {len(data)} records.')
Path('output.' + config['output']).write_text(data.to_csv_text() if config['output'] == 'csv' else data.to_json_text(), encoding='utf-8')
logger.success(f'Output to output.{config["output"]} successfully. Date: {date.today()}')  # type: ignore