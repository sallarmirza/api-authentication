from dotenv import load_dotenv
from dataclasses import dataclass
import os 

# load env variables
load_dotenv()

# set the class type
@dataclass
class Config:
    ollama_model:str
    db_url:str
    
config=Config(
    ollama_model=os.getenv('OLLAMA_MODEL'),
    db_url=os.getenv('DB_URL')
)

if not config.ollama_model or not config.db_url:
    raise ValueError("Complete Missing Config File")
    
    
    
