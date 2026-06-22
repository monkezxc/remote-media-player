from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class QueryType(str, Enum):
    semantic = 'semantic'
    title = 'title'

class SearchQuery(BaseModel):
    type: QueryType
    query: str

class PlayerAction(str, Enum):
    play = 'play'
    pause = 'pause'
    skip = 'skip'

class PlayerCommand(BaseModel):
    command: PlayerAction