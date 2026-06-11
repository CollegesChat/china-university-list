import csv
import json
from io import StringIO
from typing import Literal, NamedTuple, TypedDict


class UniversityRecord(NamedTuple):
    region: str
    university: str


class CrawlerResult(list[UniversityRecord]):
    def to_csv_text(self) -> str:
        buf = StringIO()

        writer = csv.writer(buf)
        for x in self:
            writer.writerow([x.region, x.university])

        return buf.getvalue()

    def to_json_text(self) -> str:
        data = [[x.region, x.university] for x in self]
        return json.dumps(data, ensure_ascii=False, separators=(',', ':'))


type ConfigMap = dict[str, str]


class CrawlerConfig(TypedDict):
    cn: ConfigMap
    tw: ConfigMap
    hk: ConfigMap
    mo: ConfigMap


class Config(TypedDict):
    crawler: CrawlerConfig
    output: Literal["csv", "json"]
    enabled: list[Literal["cn", "tw", "hk", "mo"]]