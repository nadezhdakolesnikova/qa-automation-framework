from interfaces.elements.web_elements.base_button import BaseButton
from interfaces.elements.web_elements.base_element import BaseElement


class ProjectFilesDrawer(BaseElement):
    LOCATOR_NAME = "app-project-files-list-drawer"

    @property
    def close_button(self) -> BaseButton:
        return BaseButton(self, data_n="ui-kit-drawer-close-button")
