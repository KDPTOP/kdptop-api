"""The client. Standard library only (urllib), so it installs anywhere."""
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

from ._operations import OPERATIONS

VERSION = "1.0.0"
BASE = "https://kdptop.com/api/v1"
_SNAKE = {re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower(): name for name in OPERATIONS}


class KDPTopError(Exception):
    """A call the API refused. `status` is the HTTP status, `code` the API's own code when it gave one
    (for example rate_limited), `retry_after` seconds when the API said how long to wait."""

    def __init__(self, status, code, message, body=None, retry_after=None):
        super().__init__(message)
        self.status, self.code, self.message, self.body, self.retry_after = status, code, message, body, retry_after


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


class KDPTop:
    def __init__(self, api_key=None, base_url=None, timeout=30.0, opener=None):
        self.api_key = api_key or os.environ.get("KDPTOP_API_KEY")
        self.base_url = (base_url or os.environ.get("KDPTOP_BASE_URL") or BASE).rstrip("/")
        self.timeout = timeout
        self._open = opener or urllib.request.urlopen
        #: The daily allowance as of the last call (the X-RateLimit headers).
        self.quota = {"limit": None, "remaining": None, "reset": None}

    def call(self, operation, **params):
        """Any operation by its id: call("getBook", asin="B0CRQHRDK1", days=30)."""
        op = OPERATIONS.get(operation) or OPERATIONS.get(_SNAKE.get(operation, ""))
        if op is None:
            raise ValueError(f'Unknown operation "{operation}". One of: {", ".join(OPERATIONS)}')
        if not self.api_key:
            raise ValueError("No API key. Pass api_key or set KDPTOP_API_KEY (free key: https://kdptop.com/developer)")
        missing = [k for k in op["required"] if params.get(k) is None]
        if missing:
            raise ValueError(f"{operation} needs {', '.join(missing)}")
        path = op["path"]
        for k in op["pathParams"]:
            path = path.replace("{%s}" % k, urllib.parse.quote(str(params[k]), safe=""))
        query = {}
        for k in op["query"]:
            v = params.get(k)
            if v is None:
                continue
            if isinstance(v, bool):
                v = "true" if v else "false"
            query[k] = ",".join(map(str, v)) if isinstance(v, (list, tuple)) else str(v)
        url = self.base_url + path + ("?" + urllib.parse.urlencode(query) if query else "")
        headers = {"Authorization": f"Bearer {self.api_key}", "Accept": "application/json",
                   "X-KDPTop-Client": f"python/{VERSION}", "User-Agent": f"kdptop-python/{VERSION}"}
        data = None
        if op["body"]:
            headers["Content-Type"] = "application/json"
            data = json.dumps({k: params[k] for k in op["body"] if k in params}).encode()
        req = urllib.request.Request(url, data=data, headers=headers, method=op["method"])
        try:
            with self._open(req, timeout=self.timeout) as res:
                self._quota(res.headers)
                text = res.read().decode("utf-8")
                return json.loads(text) if text else None
        except urllib.error.HTTPError as e:
            self._quota(e.headers)
            text = e.read().decode("utf-8", "replace")
            try:
                body = json.loads(text)
            except ValueError:
                body = text
            detail = body.get("detail") if isinstance(body, dict) else None
            if isinstance(detail, str):
                code, message = None, detail
            elif isinstance(detail, dict):
                code, message = detail.get("code"), detail.get("message") or f"HTTP {e.code}"
            elif isinstance(detail, list):
                code, message = None, "; ".join(f"{'.'.join(map(str, x.get('loc', [])))}: {x.get('msg')}" for x in detail)
            else:
                code, message = None, f"HTTP {e.code}"
            raise KDPTopError(e.code, code, message, body, _int(e.headers.get("Retry-After"))) from None

    def _quota(self, headers):
        if headers is not None and headers.get("X-RateLimit-Limit") is not None:
            self.quota = {"limit": _int(headers.get("X-RateLimit-Limit")), "remaining": _int(headers.get("X-RateLimit-Remaining")),
                          "reset": _int(headers.get("X-RateLimit-Reset"))}

    def __getattr__(self, name):
        op = _SNAKE.get(name) or (name if name in OPERATIONS else None)
        if op is None:
            raise AttributeError(name)

        def method(**params):
            return self.call(op, **params)

        method.__name__ = name
        method.__doc__ = f"{OPERATIONS[op]['summary']} ({OPERATIONS[op]['method']} {OPERATIONS[op]['path']})"
        return method

    def __dir__(self):
        return sorted(set(super().__dir__()) | set(_SNAKE))
