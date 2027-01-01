from api.project_controller.project_controller import ExerciseSpec, ProjectController, ProjectModel
from constants.project.project_types import ProjectType

async def create_active_visible_project(
    controller: ProjectController,
    project_type: ProjectType,
) -> ProjectModel:
    return ProjectModel(id=101, task_spec=ExerciseSpec(output_spec={"result": {"allowed_values": ["OK"]}}))

async def archive_project_teardown(controller: ProjectController, project: ProjectModel) -> None:
    pass
