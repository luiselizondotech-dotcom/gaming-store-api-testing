class TestFeaturedGames:
    """Tests for Steam featured games endpoint."""

    def test_get_featured_returns_200(self, api):
        response = api.get_featured_games()
        assert response.status_code == 200

    def test_featured_response_has_large_capsules(self, api):
        data = api.get_featured_games().json()
        assert "large_capsules" in data

    def test_featured_large_capsules_not_empty(self, api):
        data = api.get_featured_games().json()
        assert len(data["large_capsules"]) > 0

    def test_featured_response_has_featured_win(self, api):
        data = api.get_featured_games().json()
        assert "featured_win" in data

    def test_featured_games_have_app_id(self, api):
        data = api.get_featured_games().json()
        games = data["large_capsules"]
        assert all("id" in game for game in games)

    def test_featured_games_have_name(self, api):
        data = api.get_featured_games().json()
        games = data["large_capsules"]
        assert all("name" in game for game in games)

    def test_featured_games_have_discount_info(self, api):
        data = api.get_featured_games().json()
        games = data["large_capsules"]
        assert all("discount_percent" in game for game in games)
