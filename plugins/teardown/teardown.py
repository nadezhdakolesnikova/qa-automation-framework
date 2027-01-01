def teardown_step(func, args_names: list[str]):
    def decorator(cls):
        return cls
    return decorator
