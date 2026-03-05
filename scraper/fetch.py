import time
import requests


class Fetcher:
    def __init__(self, user_agent: str, timeout_seconds: int, delay_seconds: float):
        self.session = requests.Session()
        self.headers = {"User-Agent": user_agent}
        self.timeout = timeout_seconds
        self.delay = delay_seconds

    def get(self, url: str) -> str:
        if self.delay and self.delay > 0:
            time.sleep(self.delay)

        resp = self.session.get(url, headers=self.headers, timeout=self.timeout)
        resp.raise_for_status()
        return resp.text