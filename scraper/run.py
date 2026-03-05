from urllib.parse import urljoin
from typing import List, Dict, Any

from .config import ScrapeConfig
from .fetch import Fetcher
from .parse import parse_items, find_next_page
from .export import write_csv


def run(config_path: str) -> str:
    cfg = ScrapeConfig.load(config_path).raw

    base_url = cfg["base_url"]
    start_path = cfg["start_path"]

    req_cfg = cfg.get("request", {})
    fetcher = Fetcher(
        user_agent=req_cfg.get("user_agent", "Mozilla/5.0"),
        timeout_seconds=req_cfg.get("timeout_seconds", 20),
        delay_seconds=req_cfg.get("delay_seconds", 1.0),
    )

    item_cfg = cfg["item"]
    list_selector = item_cfg["list_selector"]
    fields = item_cfg["fields"]

    pag_cfg = cfg.get("pagination", {})
    next_selector = pag_cfg.get("next_page_selector")
    next_attr = pag_cfg.get("next_page_attr", "href")

    out_cfg = cfg.get("output", {})
    csv_path = out_cfg.get("csv_path", "output/output.csv")
    max_pages = int(out_cfg.get("max_pages", 5))

    url = urljoin(base_url, start_path)
    all_rows: List[Dict[str, Any]] = []
    page = 1

    while url and page <= max_pages:
        html = fetcher.get(url)
        all_rows.extend(parse_items(html, list_selector=list_selector, fields=fields))

        if next_selector:
            next_path = find_next_page(html, next_selector, next_attr)
            url = urljoin(base_url, next_path) if next_path else None
        else:
            url = None

        page += 1

    write_csv(csv_path, all_rows)
    return csv_path