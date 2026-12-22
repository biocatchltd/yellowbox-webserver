# yellowbox-webserver

Yellowbox service that runs a mock HTTP and websocket server for black-box tests. Derived from [Yellowbox](https://github.com/biocatchltd/yellowbox) (`yellowbox.extras.webserver`).

## Installation

```bash
pip install yellowbox-webserver
```

Python 3.14 or later is required. The server runs in a thread of the test process, so Docker is not needed to run it.

## Usage

```python
import requests
from starlette.responses import PlainTextResponse

from yellowbox_webserver import WebServer


def test_black_box():
    with WebServer("my-server").start() as server:
        endpoint = server.add_http_endpoint("GET", "/hello", PlainTextResponse("hi"))

        with endpoint.capture_calls() as calls:
            assert requests.get(server.local_url() + "/hello").text == "hi"

        calls.assert_requested_once_with(method="GET", path="/hello")
```

Use `local_url()` to connect from the host, and `container_url()` from a Docker container. For websockets, use `add_ws_endpoint` and pass `"ws"` as the URL schema.

## License

MIT. See [LICENSE](LICENSE).
