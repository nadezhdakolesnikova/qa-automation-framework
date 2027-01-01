import jj
from jj.http import GET, OK
from jj.mock import Mocked

from generated_models.models.document_file_dto import DocumentFileDto
from mock.mocked_response import mocked_response

PATH = "/api/v1/projects/{project_id}/files"


def mock_project_files(project_id: int, files: list[DocumentFileDto]) -> Mocked:
    matcher = jj.match(GET, PATH.format(project_id=project_id))
    body = [file.model_dump(mode="json", by_alias=True) for file in files]
    response = jj.Response(status=OK, json=body)
    return mocked_response(matcher, response)
