class TestTopGames:
    """Tests for Steam most played games endpoint."""

    def test_get_top_sellers_returns_200(self, api):
        response = api.get_top_sellers()
        assert response.status_code == 200

    def test_top_sellers_response_is_not_empty(self, api):
        data = api.get_top_sellers().json()
        assert len(data) > 0

    def test_top_sellers_has_top_sellers_category(self, api):
        data = api.get_top_sellers().json()
        assert "top_sellers" in data

    def test_top_sellers_items_not_empty(self, api):
        data = api.get_top_sellers().json()
        items = data["top_sellers"]["items"]
        assert len(items) > 0

    def test_top_sellers_items_have_id(self, api):
        data = api.get_top_sellers().json()
        items = data["top_sellers"]["items"]
        assert all("id" in item for item in items)

    def test_top_sellers_items_have_name(self, api):
        data = api.get_top_sellers().json()
        items = data["top_sellers"]["items"]
        assert all("name" in item for item in items)

    def test_top_sellers_has_new_releases(self, api):
        data = api.get_top_sellers().json()
        assert "new_releases" in data
