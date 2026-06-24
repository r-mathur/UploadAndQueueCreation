import requests

from config import Config


class AuthService:

    _token = None

    @staticmethod
    def get_access_token():

        if AuthService._token:
            return AuthService._token

        url = (
            "https://cloud.uipath.com/"
            "identity_/connect/token"
        )

        payload = {

            "grant_type":
                "client_credentials",

            "client_id":
                Config.UIPATH_CLIENT_ID,

            "client_secret":
                Config.UIPATH_CLIENT_SECRET,

            "scope":
                "OR.Queues OR.Queues.Read OR.Queues.Write"
        }

        response = requests.post(
            url=url,
            data=payload
        )

        response.raise_for_status()

        token = (
            response.json()[
                "access_token"
            ]
        )

        AuthService._token = token

        return token