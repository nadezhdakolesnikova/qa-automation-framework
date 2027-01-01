import vedro

from api.module_controller.module_controller import ModuleController
from api.onboarding_controller.onboarding_controller import OnboardingApiController
from common.wait_state_pollers.module.wait_module_pollers import wait_module_state
from constants.module.module_states import ModuleState
from models.validators.module.module_schemas import DefaultModuleValidator, OnboardingInfo

@vedro.context
async def open_onboarding_and_main_modules(
    onboarding_controller: OnboardingApiController,
    onboarding_module: OnboardingInfo,
    module_controller: ModuleController,
    main_module: DefaultModuleValidator,
) -> None:
    onboarding_open_response = await onboarding_controller.open_module(onboarding_module.id)
    if not onboarding_open_response.is_success:
        raise RuntimeError(
            f"Onboarding module {onboarding_module.id} was not opened: "
            f"HTTP {onboarding_open_response.status_code} {onboarding_open_response.text}"
        )

    onboarding_info_response = await onboarding_controller.get_module_properties(onboarding_module.id)
    if not onboarding_info_response.is_success:
        raise RuntimeError(
            f"Can not get onboarding module {onboarding_module.id}: "
            f"HTTP {onboarding_info_response.status_code} "
            f"{onboarding_info_response.text}"
        )

    onboarding_info = OnboardingInfo(**onboarding_info_response.json())
    if onboarding_info.status != ModuleState.OPEN:
        raise RuntimeError(f"Onboarding module {onboarding_module.id} is not ready: status={onboarding_info.status}")

    main_open_response = await module_controller.open_module(main_module.id)
    if not main_open_response.is_success:
        raise RuntimeError(
            f"Main module {main_module.id} was not opened: "
            f"HTTP {main_open_response.status_code} {main_open_response.text}"
        )

    await wait_module_state(
        module_controller,
        main_module.id,
        ModuleState.OPEN,
    )

async def create_onboarding_module(
    project_id: int,
    controller: OnboardingApiController,
    *,
    practice_exercises_in_suite_count: int,
    suites_required_to_pass: int,
) -> OnboardingInfo:
    return OnboardingInfo(id=201)

async def create_module_linked_to_onboarding(
    project_id: int,
    controller: ModuleController,
    *,
    onboarding_module_id: int,
    passing_score_value: int,
    exercises_number: int,
    control_exercises_number: int,
    practice_exercises_number: int,
) -> DefaultModuleValidator:
    return DefaultModuleValidator(id=202)

async def archive_module_cleanup(controller, module) -> None:
    pass
