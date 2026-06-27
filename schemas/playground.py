from dataclasses import dataclass
from typing import Callable, Any
from pydantic import BaseModel


@dataclass
class Tool:
    name: str
    schema: dict
    function: Callable[..., Any]


class PlaygroundRequest(BaseModel):
    text: str
    query: str