from api.exercise_controller.exercise_controller import ExercisesApiController

async def upload_exercises_to_module_no_validation_errors(
    controller: ExercisesApiController,
    module_id: int,
    *,
    required_exercises: int,
) -> None:
    pass

async def upload_practice_exercises_in_module(
    controller: ExercisesApiController,
    module_id: int,
    correct_values: list[str],
) -> None:
    pass
