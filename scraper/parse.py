from bs4 import BeautifulSoup
from typing import Dict, Any, List, Optional


def _extract_field(item_soup: BeautifulSoup, field_cfg: Dict[str, Any]) -> Any:
    selector = field_cfg["selector"]
    attr = field_cfg.get("attr", "text")

    if attr == "texts":
        nodes = item_soup.select(selector)
        return [n.get_text(strip=True) for n in nodes]

    node = item_soup.select_one(selector)
    if not node:
        return ""

    if attr == "text":
        return node.get_text(strip=True)

    return node.get(attr, "")


def parse_items(html: str, list_selector: str, fields: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for block in soup.select(list_selector):
        row = {}
        for field_name, field_cfg in fields.items():
            row[field_name] = _extract_field(block, field_cfg)
        items.append(row)
    return items


def find_next_page(html: str, next_selector: str, next_attr: str = "href") -> Optional[str]:
    soup = BeautifulSoup(html, "html.parser")
    a = soup.select_one(next_selector)
    if not a:
        return None
    return a.get(next_attr) or None