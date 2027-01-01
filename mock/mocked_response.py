import jj
from jj.mock import Mocked

def mocked_response(
    matcher: jj.Matcher,
    response: jj.Response,
    *,
    wait_for_requests: int = 1,
) -> Mocked:
    return jj.mocked(matcher, response, wait_for_requests=wait_for_requests)
