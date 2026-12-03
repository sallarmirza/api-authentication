from sqlmodel import Field,SQLModel,create_engine
from config import Config

# create engine
engine=create_engine(
    Config.db_url,echo=True
)

# table
class Token(SQLModel,Table=True):
   __tablename__="tokens"
   id:int=Field(default=None,primary_key=True)
   value:str=Field(index=True)
   secret_key_hash:str=Field(unique=True,index=True) 


def create_db():
    SQLModel.metadata.create_all(engine)
    