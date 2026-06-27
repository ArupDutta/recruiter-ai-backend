from pydantic import BaseModel

class SystemResponse(BaseModel):
    application: str
    version: str
    environment: str