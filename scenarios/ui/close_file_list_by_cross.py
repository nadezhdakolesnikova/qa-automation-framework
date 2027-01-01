import vedro
from vedro_allure_reporter import Epic, allure_labels

from constants.marks.component import ProductComponentMark
from constants.marks.severity import Severity
from contexts.projects.opened_project_page import open_project_page
from data.project.default_document_file_data import default_project_file
from data.project.default_item_stat_data import item_stat_with_one_item
from data.project.default_project_details_data import default_project
from data.project.default_upload_operation_data import new_operation_id
from mock.items_requests.mock_attach_items import mock_attach_items
from mock.items_requests.mock_project_files import mock_project_files


@allure_labels(Severity.CRITICAL, Epic(ProductComponentMark.PROJECTS))
class CloseFileListByCross(vedro.Scenario):
    subject = "Закрытие списка файлов через крестик возвращает страницу проекта"

    async def given_project(self):
        self.project = default_project()

    async def given_item_stat(self):
        self.item_stat = item_stat_with_one_item()

    async def given_project_files(self):
        self.project_files = [default_project_file()]

    async def given_project_page_opened(self):
        async with mock_project_files(self.project.id, self.project_files):
            self.page = await open_project_page()

    async def given_file_list_drawer_opened(self):
        await self.page.open_file_list_drawer()
        self.drawer = self.page.file_list_drawer

    async def when_file_list_closed_by_cross(self):
        async with mock_attach_items(
            self.project.id, new_operation_id(), wait_for_requests=0
        ) as self.attach_mock:
            await self.drawer.close_button.click()
            self.drawer_is_closed = await self.drawer.is_invisible()

    async def then_drawer_is_closed(self):
        assert self.drawer_is_closed, "Дровер не закрылся"

    def then_attach_items_request_was_not_sent(self):
        assert len(self.attach_mock.history) == 0, (
            "При закрытии списка файлов крестиком отправлен POST прикрепления элементов к проекту"
        )
