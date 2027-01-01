import vedro

from contexts.get_mocked_data.environment.get_mocked_feature_flags import get_default_feature_flags_response
from contexts.opened_page import opened_page
from interfaces.pages.project_page.project_page import ProjectPage
from mock.env_requests.mock_feature_flags import mocked_feature_flags
from mock.env_requests.mock_myself import mocked_myself
from mock.projects_requests.mock_projects_search import mock_projects
from pages.page_url_builder import PageUrlBuilder


@vedro.context
async def open_project_page() -> ProjectPage:
    async with (
        mocked_myself({"myself": True}),
        mocked_feature_flags(get_default_feature_flags_response()),
        mock_projects(),
    ):
        page = await opened_page(ProjectPage, PageUrlBuilder().projects_page())
    return page

