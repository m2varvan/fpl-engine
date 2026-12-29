import requests

"""
bootstrap-static/ : All players, teams, gameweek schedule, current prices
fixtures/ : Every match with FDR (Fixture difficulty rating)
element-summary/{id}/ : Full per player history by gameweek
event/{gw}/live/ : Live bonus points, actual minutes played
"""
class FPLClient:
    # Class atributes shared across all instances
    BASE_URL = "https://fantasy.premierleague.com/api"

    def __init__(self):
        # Session is a class within requests it allows you to keep a HTTP connection open allowing for multiple API requests without having to open and close the connection every time
        self.session = requests.Session()

    def _get(self, endpoint: str):
        url = f"{self.BASE_URL}/{endpoint}"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def fetch_bootstrap(self):
        """
        The master endpoint. Returns every player, team, gameweek, and
        current prices in one call.
        """
        return self._get("bootstrap-static/")

    def fetch_fixtures(self):
        """
        All fixtures for the season with FDR (Fixture difficulty data) scores.
        """
        return self._get("fixtures")

    def fetch_player_history(self, player_id: int):
        """
        Per-player historical stats broken down by gameweek
        This is where actual points, minutes, xG etc. live
        """
        endpoint = f"element-summary/{player_id}/"
        return self._get(endpoint)
