from dotenv import load_dotenv
from dataclasses import dataclass
import os 

# load env variables
load_dotenv()

# set the class type
@dataclass
class Config:
    ollama_model:str=os.getenv('OLLAMA_MODEL')
    db_url:str=os.getenv('DB_URL')