import jj
from jj.http import GET, OK
from jj.mock import Mocked

from mock.mocked_response import mocked_response


def mocked_myself(user_data: dict) -> Mocked:
    matcher = jj.match(GET, "/api/v1/users/me")
    response = jj.Response(status=OK, json=user_data)
    return mocked_response(matcher, response)
