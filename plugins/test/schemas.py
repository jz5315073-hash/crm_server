from pydantic import BaseModel

class ReportCreate(BaseModel):
    title: str

class ReportOut(BaseModel):
    id: int
    title: str

    class Config:
        orm_mode = True
