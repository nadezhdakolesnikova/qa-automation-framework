from dataclasses import dataclass

@dataclass
class ExerciseSpec:
    output_spec: dict

@dataclass
class ProjectModel:
    id: int
    task_spec: ExerciseSpec

class ProjectController:
    pass

