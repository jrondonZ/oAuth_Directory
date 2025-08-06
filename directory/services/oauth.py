#Handles token generation

from oauthlib.oauth2 import BackendApplicationClient
from requests_oauthlib import OAuth2Session
from django.conf import settings


def get_oauth_token(session):
    #Obtaining an access token from Microsoft Entra using client credentials
    
    token = session.fetch_token(
        token_url=settings.OAUTH_TOKEN_URL,
        client_id=settings.OAUTH_CLIENT_ID,
        client_secret=settings.OAUTH_CLIENT_SECRET,
        scope=settings.OAUTH_SCOPE
    )
    
    return token

def create_oauth_session():
    client = BackendApplicationClient(client_id=settings.OAUTH_CLIENT_ID)
    oauth = OAuth2Session(client=client)

    get_oauth_token(oauth)

    return oauth

#----------------------------------------------------------------------------------------------
