import re
from typing import cast

import niquests
from loguru import logger
from lxml import etree  # type: ignore

from src.models import CrawlerResult, UniversityRecord
from src.setting import config


@logger.catch
def get_results():
    html = cast(bytes, niquests.get(config['crawler']['mo']['url']).content)

    html = etree.HTML(html.decode())

    div = html.xpath('//div[contains(@class, "TRS_Editor")]')[0]

    text = '\n'.join(div.itertext())

    pattern = re.compile(r'.+(大学|学院)$')

    universities = [
        line.strip() for line in text.splitlines() if pattern.match(line.strip())
    ]
    result = CrawlerResult([UniversityRecord('澳门', name) for name in universities])
    return result
