from rest_framework.authentication import TokenAuthentication

class CustomBearerToken(TokenAuthentication):
    keyword = "Bearer"