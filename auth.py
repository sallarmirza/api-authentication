import hashlib
from fastapi.security.api_key import APIKeyHeader
from fastapi import Depends
from model import Token


api_key_header=APIKeyHeader(
name='X-API-Key',
auto_error=True    
)


import hashlib

from fastapi import HTTPException, Depends
from fastapi.security import APIKeyHeader
from sqlmodel import Session, select

from model import Token, engine


# Extract API key from the request header
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=True
)



import hashlib

from fastapi import HTTPException, Depends
from fastapi.security import APIKeyHeader
from sqlmodel import Session, select

from model import Token, engine


# Extract API key from the request header
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=True
)


def get_api_key(api_key: str = Depends(api_key_header)) -> Token:
    # Hash the key received from the client
    secret_key_hash = hashlib.sha256(
        api_key.encode("utf-8")
    ).hexdigest()

    # Find the matching key in the database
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

    
