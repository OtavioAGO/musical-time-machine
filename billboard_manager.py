from requests_cache import CachedSession
from bs4 import BeautifulSoup
BAKEBOARD_ULR = "https://appbrewery.github.io/bakeboard-hot-100"

class BillboardManager:

    def __init__(self):
        self.session = CachedSession("bs4-cache")

    def search_top_100(self, year):
        res = self.session.get(f"{BAKEBOARD_ULR}/{year}/")
        content = res.text
        soup = BeautifulSoup(content, "html.parser")
        musics = [music.text for music in soup.find_all(name="h3", class_="chart-entry__title")]
        return musics