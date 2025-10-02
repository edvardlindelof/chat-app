from pydantic import BaseModel, Field
from typing import Literal


class AISDKMessagePart(BaseModel):
   type: Literal["text"]  # TODO consider supporting other part types
   text: str

class AISDKMessage(BaseModel):
   role: Literal["user", "assistant", "system"]
   parts: list[AISDKMessagePart]

class AISDKRequest(BaseModel):
    id: str
    messages: list[AISDKMessage]
    trigger: str
    first: bool = False

class Event(BaseModel):
    type: Literal["event"] = "event"
    number: int

class A(BaseModel):
    a_field: int

class B(A):
    type: Literal["b"] = "b"
    b_field: str

class C(A):
    c_field: str

class ChatEvent(BaseModel):
    id: str = ""
    event: Event | B = Field(discriminator="type")  # discriminator recommended by both pydantic and typescript expertise