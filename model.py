
from sqlmodel import Field, SQLModel, create_engine
from config import Config


engine = create_engine(
    Config.db_url,
    echo=True
)


class Token(SQLModel, table=True):
    __tablename__ = "tokens"

    id: int | None = Field(default=None, primary_key=True)
    value: str = Field(index=True, unique=True)
    secret_key_hash: str = Field(unique=True, index=True)


def create_db():
    SQLModel.metadata.create_all(engine)
