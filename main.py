import os
from dotenv import load_dotenv
from billboard_manager import BillboardManager
from spotify_manager import SpotifyManager

load_dotenv()

spotify_manager = SpotifyManager(os.getenv("spotipy_client_id"), os.getenv("spotipy_client_secret"), os.getenv("spotipy_redirect_uri"))
billboard_manager = BillboardManager()

year = input("Which year do you want to travel to? YYYY-MM-DD: ")
top_100 = billboard_manager.search_top_100(year)
print(top_100)
