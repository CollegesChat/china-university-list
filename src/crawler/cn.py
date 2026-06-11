from io import BytesIO
from typing import cast

import niquests
import pandas as pd
from loguru import logger

from src.models import CrawlerResult, UniversityRecord
from src.setting import config


@logger.catch
def normalize_province(name: str) -> str:
    if name.endswith(('省', '市')):
        return name[:-1]

    kvMap = {
        '新疆维吾尔自治区': '新疆',
        '内蒙古自治区': '内蒙古',
        '广西壮族自治区': '广西',
        '宁夏回族自治区': '宁夏',
        '西藏自治区': '西藏',
    }
    if name in kvMap:
        return kvMap[name]
    return name


@logger.catch
def get_results() -> CrawlerResult:
    cities = niquests.get(config['crawler']['cn']['cities_json']).json()
    provinces = niquests.get(config['crawler']['cn']['provinces_json']).json()
    areas = niquests.get(config['crawler']['cn']['areas_json']).json()

    province_map = {p['code'][:2]: p['name'] for p in provinces}
    city_to_province: dict[str, str] = {
    c['name']: normalize_province(province_map[c['code'][:2]]) for c in cities
} | {'天津市': '天津', '上海市': '上海', '重庆市': '重庆', '临夏州': '甘肃', "北京市": "北京"}
    area_to_province: dict[str, str] = {
        a['name']: normalize_province(province_map[a['code'][:2]]) for a in areas
    }

    resp = niquests.get(config['crawler']['cn']['xls'])
    resp.raise_for_status()

    # 用 BytesIO 包装二进制内容
    df = pd.read_excel(BytesIO(cast(bytes, resp.content)), skiprows=2)
    df = df[['学校名称', '所在地']]
    df = df.dropna(subset=['所在地'])

    records = [
        UniversityRecord(
            region=city_to_province.get(city, area_to_province.get(city, f'未知:{city}')),
            university=university,
        )
        for university, city in zip(
            df['学校名称'],
            df['所在地'],
            strict=True,
        )
    ]
    # print({record.region for record in records if record.region.startswith('未知:')})
    # 防止各种奇葩的代称 ⬆️
    return CrawlerResult(records)