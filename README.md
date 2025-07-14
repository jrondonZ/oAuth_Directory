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

## Resources
- [Django](https://docs.djangoproject.com/en/5.2/intro/tutorial01/)
- [Entra](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra)
- [Writing Tests in Django](https://docs.djangoproject.com/en/5.2/topics/testing/overview/)
