import pytest
from utils.api_client import SteamAPIClient

# Popular Steam App IDs for testing
COUNTER_STRIKE_ID = 730      # Counter-Strike 2 (free to play)
DOTA2_ID = 570               # Dota 2 (free to play)
PORTAL2_ID = 620             # Portal 2

@pytest.fixture(scope="session")
def api():
    """Base Steam API client available for all tests."""
    return SteamAPIClient()

@pytest.fixture(scope="session")
def cs2_app_id():
    return COUNTER_STRIKE_ID

@pytest.fixture(scope="session")
def dota2_app_id():
    return DOTA2_ID

@pytest.fixture(scope="session")
def portal2_app_id():
    return PORTAL2_ID
