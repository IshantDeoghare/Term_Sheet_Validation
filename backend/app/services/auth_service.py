from app.core.security import create_access_token
from app.schemas.auth import Token

class AuthService:
    async def authenticate_user(self, email: str, password: str) -> Token | None:
        # Placeholder: replace with real DB lookup + hashed password verification
        if email == 'admin@financecorp.com' and password == 'StrongPassword123':
            access_token = create_access_token(subject=email)
            return Token(access_token=access_token)
        return None
