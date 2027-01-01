import jj
from jj.http import OK, POST
from jj.mock import Mocked

from generated_models.models.batch_operation_info_dto import BatchOperationInfoDto
from mock.mocked_response import mocked_response

PATH = "/api/v1/projects/{project_id}/items"


def mock_attach_items(
    project_id: int,
    operation_id: str,
    *,
    wait_for_requests: int = 1,
) -> Mocked:
    matcher = jj.match(POST, PATH.format(project_id=project_id))
    operation = BatchOperationInfoDto(id=operation_id)
    response = jj.Response(status=OK, json=operation.model_dump(mode="json", by_alias=True))
    return mocked_response(matcher, response, wait_for_requests=wait_for_requests)
