from mimesis import Field

def new_operation_id(*, seed: int | None = None) -> str:
    field = Field(seed=seed) if seed is not None else Field()
    return str(field("uuid"))
