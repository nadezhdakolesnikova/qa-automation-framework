import jj
from jj.http import GET, OK
from jj.mock import Mocked
from mock.mocked_response import mocked_response

def mocked_feature_flags(flags: dict) -> Mocked:
    return mocked_response(jj.match(GET, "/api/v1/feature-flags"), jj.Response(status=OK, json=flags))
