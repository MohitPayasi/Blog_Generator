from pydantic import BaseModel, Field
from typing import TypedDict



class Blog(BaseModel):
    title:str=Field(description=' The title of the Blog Post --  ')
    content:str=Field(description=' The Mian content of Blog  ---  ')

class BlogState(TypedDict):
    topic:str
    blog:Blog
    current_language:str