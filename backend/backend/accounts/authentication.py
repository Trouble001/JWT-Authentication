
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.authentication import CSRFCheck


class JWTAuthenticationFromCookie(JWTAuthentication):
    def enforce_csrf(self, request):
        check = CSRFCheck(lambda request: None)
        check.process_request(request)
        reason = check.process_view(request, None, (), {})

        if reason:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(f"CSRF Failed: {reason}")

    def authenticate(self, request):
        raw_token = request.COOKIES.get("access")

        if raw_token is None:
            return None

        # Enforce CSRF protection for cookie-authenticated requests.
        self.enforce_csrf(request)

        try:
            validated_token = self.get_validated_token(raw_token)
            return self.get_user(validated_token), validated_token
        except Exception:
            raise AuthenticationFailed("Invalid or expired token")
