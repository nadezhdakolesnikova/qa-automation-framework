from interfaces.elements.web_elements.element_attributes import Clickable, Textable


class BaseButton(Clickable, Textable):
    """Элементы, при клике в которые происходит какое-то действие."""

    LOCATOR_NAME = "ui-kit-button"

    async def has_disabled(self) -> bool:
        """
        Возвращает True, если элемент задизейблен
        """
        return await self.get_attribute("disabled") is not None

    async def has_aria_selected(self) -> bool:
        """
        Возвращает True, если элемент выбран
        """
        return await self.get_attribute("aria-selected") == "true"
