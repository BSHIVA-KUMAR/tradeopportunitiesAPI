from uuid import uuid4

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import settings


class SessionMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        session_cookie_name = settings.session_cookie_name
        session_id = request.cookies.get(session_cookie_name)

        created = False
        if not session_id:
            session_id = str(uuid4())
            created = True

        request.state.session_id = session_id
        response = await call_next(request)

        if created:
            response.set_cookie(
                key=session_cookie_name,
                value=session_id,
                httponly=True,
                secure=False,
                samesite="lax",
                max_age=7 * 24 * 60 * 60,
            )
        return response
