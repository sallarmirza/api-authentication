
import hashlib

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from sqlmodel import Session, select

from model import Token, engine


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def get_api_key(
    api_key: str | None = Depends(api_key_header)
) -> Token:

    # Reject missing API keys
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="API key is missing"
        )

    # Hash the key received from the client
    secret_key_hash = hashlib.sha256(
        api_key.encode("utf-8")
    ).hexdigest()

    # Check the database
    with Session(engine) as session:
        statement = select(Token).where(
            Token.secret_key_hash == secret_key_hash
        )

        token = session.exec(statement).first()

        if token is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid API key"
            )

        return token
