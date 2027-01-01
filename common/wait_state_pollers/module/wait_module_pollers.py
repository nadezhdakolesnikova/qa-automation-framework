from httpx import Response
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_fixed

from api.module_controller.module_controller import ModuleController
from api.student_controller.student_controller import StudentSubmissionsController
from api.submission_controller.submissions_controller import SubmissionController
from constants.exercise.exercise_status import ExerciseStatus
from constants.module.module_states import ModuleState

@retry(
    retry=retry_if_exception_type(TimeoutError),
    wait=wait_fixed(10),
    stop=stop_after_attempt(6),
    reraise=True,
)
async def wait_module_submission_accepted(
    submissions_controller: SubmissionController,
    target_module_id: int,
    submission_id: str,
) -> Response:
    response = await submissions_controller.get_all_module_solutions(
        module_id=target_module_id,
    )

    if not response.is_success:
        raise RuntimeError(
            f"Can not get solutions to module {target_module_id} "
            f"for reason {response.text}"
        )

    submission = next(
        (
            item
            for item in response.json().get("items", [])
            if item["id"] == submission_id
            and item["status"] == ExerciseStatus.ACCEPTED
            and item["solutions"]
        ),
        None,
    )

    if submission:
        return response

    raise TimeoutError(
        f"Submission {submission_id} was not accepted in module {target_module_id}"
    )

async def wait_module_submission_available(
    student: StudentSubmissionsController,
    module_id: int,
) -> Response:
    return await student.assign_module_to_student(module_id)

async def wait_module_state(
    module_controller: ModuleController,
    module_id: int,
    expected_state: ModuleState,
) -> None:
    pass
