from src.crawler.cn import get_results as get_cn_results
from src.crawler.hk import get_results
from src.crawler.mo import get_results as get_mo_results
from src.crawler.tw import get_results as get_tw_results

print(get_results())
print(get_tw_results())
print(get_cn_results())
print(get_mo_results())