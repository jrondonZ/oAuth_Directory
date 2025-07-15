# Directory OAuth Implementation
This is a project to act as a proof of concept for the proposed Layer7 OAuth implementation..

## Project Requirements
1) User should be able to search names on the Directory Endpoint
2) User should be able to get a list of results back from the endpoint and select one
3) User should be able to see an individual's record
4) Requests should occur within and outside of the OAuth token validity period
    - Two inside the token validity
    - One inside and one outside (how are we handling token regeneration)
5) Include tests for code
    - [Unit](https://docs.python.org/3/library/unittest.html#module-unittest)
    - [End to End](https://playwright.dev/docs/intro)

## Developing
### Setting up a Python `venv`
Run the following commands to create a virtual env and then source it:

```sh
python3 -m venv ./directory-oauth
source ./directory-oauth/bin/activate
```

This should create and load in a virtual environment where you can install required dependencies.

See also: https://docs.python.org/3/library/venv.html

### Running the Server
```sh
python3 manage.py runserver
```

## Resources
- [Django](https://docs.djangoproject.com/en/5.2/intro/tutorial01/)
- [Entra](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra)
- [Writing Tests in Django](https://docs.djangoproject.com/en/5.2/topics/testing/overview/)
