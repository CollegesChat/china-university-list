import csv
import json
from typing import Literal, NamedTuple, TypedDict


class UniversityRecord(NamedTuple):
    region: str
    university: str


class CrawlerResult(list[UniversityRecord]):
    def to_csv(self, path: str):
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            for x in self:
                writer.writerow([x.region, x.university])

    def to_json(self, path: str):
        data = [[x.region, x.university] for x in self]

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)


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