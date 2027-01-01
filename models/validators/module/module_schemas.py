from pydantic import BaseModel
from constants.module.module_states import ModuleState

class DefaultModuleValidator(BaseModel):
    id: int
    status: ModuleState = ModuleState.OPEN

class OnboardingInfo(BaseModel):
    id: int
    status: ModuleState = ModuleState.OPEN
