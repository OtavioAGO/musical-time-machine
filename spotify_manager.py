import spotipy
from spotipy.oauth2 import SpotifyOAuth

class SpotifyManager:
    def __init__(self, client_id, client_secret, redirect_uri):
        self.scope = "playlist-modify-private"
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id, client_secret=client_secret,
                                                            redirect_uri=redirect_uri, scope=self.scope,
                                                            cache_path="token.txt"))
        self.user_id = self.sp.current_user()["id"]

    def create_top100_playlist(self, tracks, year):
        songs_uri = []
        for track in tracks:
            song = self.sp.search(q=f"track:{track} year:{year}", type="track")
            print(song)
            try:
                uri = song["tracks"]["items"][0]["uri"]
                songs_uri.append(uri)
            except IndexError:
                print(f"{song} doesn't exist in Spotify. Skipped.")
        print(songs_uri)
        playlist = self.sp.current_user_playlist_create(f"Top 100 {year}", description=f"Bakeboard top 100 from {year}", public = False)
        self.sp.playlist_add_items(playlist["id"], songs_uri)