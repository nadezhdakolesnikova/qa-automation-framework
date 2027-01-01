import httpx
import vedro
from vedro_allure_reporter import Epic, Feature, Story, allure_labels

from api.exercise_controller.exercise_controller import ExercisesApiController
from api.module_controller.module_controller import ModuleController
from api.onboarding_controller.onboarding_controller import OnboardingApiController
from api.project_controller.project_controller import ProjectController
from api.student_controller.student_controller import StudentSubmissionsController
from constants.allure_labels.allure_labels import PlatformEpics, PlatformFeatures, PlatformStories
from constants.project.project_types import ProjectType
from contexts.exercise.exercise_contexts import (
    upload_exercises_to_module_no_validation_errors,
    upload_practice_exercises_in_module,
)
from contexts.module.module_contexts import (
    archive_module_cleanup,
    create_module_linked_to_onboarding,
    create_onboarding_module,
    open_onboarding_and_main_modules,
)
from constants.project.project_contexts import archive_project_teardown, create_active_visible_project
from plugins.teardown.teardown import teardown_step


@allure_labels(
    Epic(PlatformEpics.MODULES),
    Feature(PlatformFeatures.ONBOARDING),
    Story(PlatformStories.BASIC),
)
@teardown_step(archive_module_cleanup, ["module_controller", "main_module"])
@teardown_step(archive_module_cleanup, ["onboarding_controller", "onboarding_module"])
@teardown_step(archive_project_teardown, ["project_controller", "project"])
class CompleteOnboardingFlowNegative(vedro.Scenario):
    subject = "Негатив: Запрос основного задания до прохождения вводного модуля"

    async def given_api_controllers(self):
        self.project_controller = ProjectController()
        self.module_controller = ModuleController()
        self.onboarding_controller = OnboardingApiController()
        self.student = StudentSubmissionsController()
        self.exercise_controller = ExercisesApiController()

    async def given_project_created(self):
        self.project = await create_active_visible_project(
            self.project_controller,
            ProjectType.CLASSIFICATION,
        )
        allowed_values = self.project.task_spec.output_spec["result"]["allowed_values"]
        self.correct_value = allowed_values[0]

    async def given_onboarding_module_created(self):
        self.onboarding_module = await create_onboarding_module(
            self.project.id,
            self.onboarding_controller,
            practice_exercises_in_suite_count=5,
            suites_required_to_pass=1,
        )

    async def given_practice_exercises_uploaded(self):
        await upload_practice_exercises_in_module(
            self.exercise_controller,
            self.onboarding_module.id,
            [self.correct_value],
        )

    async def given_main_module_created(self):
        self.main_module = await create_module_linked_to_onboarding(
            self.project.id,
            self.module_controller,
            onboarding_module_id=self.onboarding_module.id,
            passing_score_value=80,
            exercises_number=5,
            control_exercises_number=0,
            practice_exercises_number=0,
        )

    async def given_main_exercises_uploaded(self):
        await upload_exercises_to_module_no_validation_errors(
            self.exercise_controller,
            self.main_module.id,
            required_exercises=10,
        )

    async def given_onboarding_and_main_modules_opened(self):
        await open_onboarding_and_main_modules(
            self.onboarding_controller,
            self.onboarding_module,
            self.module_controller,
            self.main_module,
        )

    async def when_main_submission_requested(self):
        self.main_submission_resp = (
            await self.student.assign_module_to_student(
                self.main_module.id
            )
        )

    async def then_main_submission_request_failed(self):
        assert not self.main_submission_resp.is_success

    async def then_main_submission_not_found(self):
        assert self.main_submission_resp.status_code == httpx.codes.NOT_FOUND
