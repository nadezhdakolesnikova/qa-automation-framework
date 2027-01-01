class SimpleElement:
    def __init__(self, parent=None, *, data_n: str | None = None) -> None:
        self.parent = parent
        self.data_n = data_n

    async def get_attribute(self, name: str) -> str | None:
        return None

    async def wait_for_state(self, state: str) -> None:
        pass

    async def is_invisible(self) -> bool:
        return True

class Clickable(SimpleElement):
    async def click(self) -> None:
        pass

class Textable(SimpleElement):
    async def text(self) -> str:
        return ""
