from pydantic import BaseModel

class ProjectDetailsDto(BaseModel):
    id: int
    name: str

def default_project() -> ProjectDetailsDto:
    return ProjectDetailsDto(id=101, name="Demo Project")
