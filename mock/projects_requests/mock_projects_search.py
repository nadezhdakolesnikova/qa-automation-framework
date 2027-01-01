import jj
from jj.http import GET, OK
from jj.mock import Mocked
from mock.mocked_response import mocked_response

def mock_projects() -> Mocked:
    return mocked_response(jj.match(GET, "/api/v1/projects"), jj.Response(status=OK, json=[]))
