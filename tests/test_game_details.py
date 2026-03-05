import pytest


class TestGameDetails:
    """Tests for Steam app details endpoint."""

    def test_get_cs2_details_returns_200(self, api, cs2_app_id):
        response = api.get_app_details(cs2_app_id)
        assert response.status_code == 200

    def test_get_cs2_details_success_is_true(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        assert data[str(cs2_app_id)]["success"] is True

    def test_get_cs2_has_correct_name(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        name = data[str(cs2_app_id)]["data"]["name"]
        assert "Counter-Strike" in name

    def test_get_cs2_type_is_game(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        app_type = data[str(cs2_app_id)]["data"]["type"]
        assert app_type == "game"

    def test_get_cs2_supports_windows(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        platforms = data[str(cs2_app_id)]["data"]["platforms"]
        assert platforms["windows"] is True

    def test_get_cs2_has_screenshots(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        screenshots = data[str(cs2_app_id)]["data"]["screenshots"]
        assert len(screenshots) > 0

    def test_get_cs2_has_description(self, api, cs2_app_id):
        data = api.get_app_details(cs2_app_id).json()
        description = data[str(cs2_app_id)]["data"]["short_description"]
        assert len(description) > 0

    def test_get_dota2_details_returns_200(self, api, dota2_app_id):
        response = api.get_app_details(dota2_app_id)
        assert response.status_code == 200

    def test_get_dota2_success_is_true(self, api, dota2_app_id):
        data = api.get_app_details(dota2_app_id).json()
        assert data[str(dota2_app_id)]["success"] is True

    def test_get_portal2_details_returns_200(self, api, portal2_app_id):
        response = api.get_app_details(portal2_app_id)
        assert response.status_code == 200

    def test_get_invalid_app_id_returns_false(self, api):
        data = api.get_app_details(99999999).json()
        assert data["99999999"]["success"] is False

    @pytest.mark.parametrize("app_id", [730, 570, 620])
    def test_multiple_games_return_200(self, api, app_id):
        response = api.get_app_details(app_id)
        assert response.status_code == 200
