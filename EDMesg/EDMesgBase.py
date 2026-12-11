# free signals: https://194-242-56-10.sslip.io/m/gh
from abc import ABC
from pydantic import BaseModel
from typing import Any


class EDMesgAction(BaseModel, ABC):
    pass


class EDMesgWelcomeAction(EDMesgAction):
    pass


class EDMesgEvent(BaseModel, ABC):
    pass


class EDMesgEnvelope(BaseModel):
    type: str
    data: dict[str, Any]
