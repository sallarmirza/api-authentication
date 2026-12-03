
import secrets
import hashlib

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

from model import Token, engine, create_db


# Application startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(
    title="Ollama API",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Generate an API key
def create_api_key(value: str) -> str:

    secret_key = secrets.token_hex(32)

    secret_key_hash = hashlib.sha256(
        secret_key.encode("utf-8")
    ).hexdigest()

    try:
        with Session(engine) as session:
            token = Token(
                value=value,
                secret_key_hash=secret_key_hash
            )

            session.add(token)
            session.commit()

        return secret_key

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to create API key"
        )


# Delete an API key
def delete_token_from_db(value: str) -> bool:

    try:
        with Session(engine) as session:

            statement = select(Token).where(
                Token.value == value
            )

            token = session.exec(statement).first()

            if token is None:
                return False

            session.delete(token)
            session.commit()

        return True

    except Exception:
        return False


# Generate key endpoint
@app.post("/key/{value}")
def generate_key(value: str):

    secret_key = create_api_key(value)

    return {
        "message": "API key generated",
        "api_key": secret_key
    }


# Delete key endpoint
@app.delete("/key/{value}")
def delete_token(value: str):

    result = delete_token_from_db(value)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="API key not found"
        )

    return {
        "message": "API key deleted successfully"
    }


@app.get("/")
def status():
    return {
        "message": "System Up and Running"
    }
