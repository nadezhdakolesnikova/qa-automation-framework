from interfaces.elements.web_elements.base_button import BaseButton
from interfaces.pages.base_page_component.base_page_layout import PageBaseLayout
from interfaces.pages.project_page.project_files_drawer import ProjectFilesDrawer
from interfaces.pages.project_page.project_items_section import ProjectItemsSection
from interfaces.pages.project_page.upload_files_drawer import UploadFilesDrawer


class ProjectPage(PageBaseLayout):
    @property
    def upload_button(self) -> BaseButton:
        return BaseButton(self, data_n="app-project-upload-button")

    @property
    def start_button(self) -> BaseButton:
        return BaseButton(self, data_n="app-project-start-button")

    @property
    def items_section(self) -> ProjectItemsSection:
        return ProjectItemsSection(self)

    @property
    def upload_drawer(self) -> UploadFilesDrawer:
        return UploadFilesDrawer(self)

    @property
    def menu_button(self) -> BaseButton:
        return BaseButton(self, data_n="app-project-upload-actions-menu")

    @property
    def view_files_menu_item(self) -> BaseButton:
        return BaseButton(self, data_n="app-project-view-files-menu-item")

    @property
    def file_list_drawer(self) -> ProjectFilesDrawer:
        return ProjectFilesDrawer(self)

    async def open_file_list_drawer(self) -> None:
        await self.menu_button.click()
        await self.view_files_menu_item.click()
        await self.file_list_drawer.close_button.wait_for_state("visible")
