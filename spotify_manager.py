import spotipy
from spotipy.oauth2 import SpotifyOAuth

class SpotifyManager:
    def __init__(self, client_id, client_secret, redirect_uri):
        self.scope = "playlist-modify-private"
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id, client_secret=client_secret,
                                                            redirect_uri=redirect_uri, scope=self.scope,
                                                            cache_path="token.txt"))
        self.user_id = self.sp.current_user()["id"]