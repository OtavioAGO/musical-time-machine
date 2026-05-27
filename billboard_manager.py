from requests_cache import CachedSession
from bs4 import BeautifulSoup
BAKEBOARD_ULR = "https://appbrewery.github.io/bakeboard-hot-100"

class BillboardManager:

    def __init__(self):
        self.session = CachedSession("bs4-cache")

    def search_top_100(self, date):
        res = self.session.get(f"{BAKEBOARD_ULR}/{date}/")
        content = res.text
        soup = BeautifulSoup(content, "html.parser")
        tracks = [track.text for track in soup.find_all(name="h3", class_="chart-entry__title")]
        return tracks