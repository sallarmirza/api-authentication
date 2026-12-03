
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import secrets
import hashlib
from sqlmodel import Session, select
from model import Token, engine

app = FastAPI(title="Ollama API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/key/{value}")
def generate_key(value: str):
    secret_key = create_api_key(value)

    return {
        "message": "API key generated",
        "api_key": secret_key
    }

@app.delete("/key/{value}")
def delete_token(value: str) -> dict:
    """Delete an API key."""

    result = delete_token_from_db(value)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="API key not found"
        )

    return {"message": "API key deleted successfully"}


@app.get("/")
def status():
    return {"message": "System Up and Running"}


def create_api_key(value: str) -> str:
    # Generate a random 256-bit API key
    secret_key = secrets.token_hex(32)

    # Hash it before storing
    key_hash = hashlib.sha256(
        secret_key.encode("utf-8")
    ).hexdigest()

    try:
        with Session(engine) as session:
            token = Token(
                value=value,
                key_hash=key_hash
            )

            session.add(token)
            session.commit()

        # Return original key only once
        return secret_key

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to create API key"
        )


def delete_token_from_db(value: str) -> bool:
    """Delete a token from the database."""

    try:
        with Session(engine) as session:

            statement = select(Token).where(Token.value == value)

            token = session.exec(statement).first()

            if token is None:
                return False

            session.delete(token)
            session.commit()

        return True

    except Exception:
        return False
