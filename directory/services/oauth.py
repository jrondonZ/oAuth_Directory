#Handles token generation/refresh

from oauthlib.oauth2 import BackendApplicationClient
from requests_oauthlib import OAuth2Session
from django.conf import settings

def get_oauth_token():
    #Obtaining an access token from Microsoft Entra using client credentials
    client = BackendApplicationClient(client_id=settings.OAUTH_CLIENT_ID)
    oauth = OAuth2Session(client=client)
    
    token = oauth.fetch_token(
        token_url=settings.OAUTH_TOKEN_URL,
        client_id=settings.OAUTH_CLIENT_ID,
        client_secret=settings.OAUTH_CLIENT_SECRET
    )
    
    return token['access_token']

token_url="https://login.microsoftonline.com/dd8cbebb-2139-4df8-b411-4e3e87abeb5c/oauth2/v2.0/token",
client_id="f34351ff-32e4-4f68-bc64-6439bd779dfb",
client_secret="8847b3f9-4ef3-4a3b-bf4b-285023222224"

OAUTH_CLIENT_ID = f34351ff-32e4-4f68-bc64-6439bd779dfb
OAUTH_CLIENT_SECRET = 8847b3f9-4ef3-4a3b-bf4b-285023222224
OAUTH_TOKEN_URL = "https://login.microsoftonline.com/dd8cbebb-2139-4df8-b411-4e3e87abeb5c/oauth2/v2.0/token"