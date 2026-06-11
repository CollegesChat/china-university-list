from collections.abc import Callable
from importlib import import_module
from pathlib import Path

from src.models import CrawlerResult
from src.setting import config

data: CrawlerResult = CrawlerResult()
for region in config['enabled']:
    module = import_module(f'src.crawler.{region}')
    get_results: Callable[[], CrawlerResult] = module.get_results
    for record in get_results():
        data.append(record)
Path('output.' + config['output']).write_text(data.to_csv_text() if config['output'] == 'csv' else data.to_json_text(), encoding='utf-8')
