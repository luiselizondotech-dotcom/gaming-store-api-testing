import requests

class SteamAPIClient:
    """
    Reusable HTTP client for Steam public API endpoints.
    """
    STORE_URL = "https://store.steampowered.com/api"
    STEAM_URL = "https://api.steampowered.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get_app_details(self, app_id: int) -> requests.Response:
        """Get full details of a game by its Steam App ID."""
        return self.session.get(
            f"{self.STORE_URL}/appdetails",
            params={"appids": app_id, "cc": "us", "l": "en"}
        )

    def get_featured_games(self) -> requests.Response:
        """Get currently featured games on Steam store."""
        return self.session.get(f"{self.STORE_URL}/featured")

    def get_app_reviews(self, app_id: int) -> requests.Response:
        """Get user reviews for a specific game."""
        return self.session.get(
            f"{self.STORE_URL}/appreviews/{app_id}",
            params={"json": 1, "language": "english", "num_per_page": 5}
        )

    def get_top_sellers(self) -> requests.Response:
        """Get top selling games on Steam."""
        return self.session.get(f"{self.STORE_URL}/featuredcategories")
