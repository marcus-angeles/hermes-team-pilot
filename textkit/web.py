"""Web helpers."""

import urllib.parse
import urllib.request

MAX_BYTES = 1_048_576


def _require_https(url: str) -> None:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        raise ValueError("only https:// URLs with a host are allowed")


class _HttpsOnlyRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Apply the https-only rule to every redirect target, not just the first URL."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        _require_https(newurl)
        request = super().redirect_request(req, fp, code, msg, headers, newurl)
        # The stdlib calls fp.read() with no size next. Closing first stops the
        # redirect body being buffered without limit.
        fp.close()
        return request


_opener = urllib.request.build_opener(_HttpsOnlyRedirectHandler)


def fetch_text(url: str, timeout: float = 10.0) -> str:
    """Download the ``https://`` page at ``url`` and return it decoded as UTF-8.

    ``timeout`` (seconds) applies to each blocking socket operation, not to the
    download as a whole. There are no retries. A connection cut short can return
    a partial page without an error. Private and local hosts are not blocked, so
    do not pass untrusted URLs without host filtering.

    Raises ValueError if ``url`` or a redirect target is not https with a host, or
    if the response is larger than MAX_BYTES. UnicodeDecodeError (invalid UTF-8),
    urllib.error.URLError (including HTTPError) and TimeoutError propagate.
    """
    _require_https(url)
    request = urllib.request.Request(url)
    with _opener.open(request, timeout=timeout) as response:
        length = response.headers.get("Content-Length", "")
        if length.isdecimal() and int(length) > MAX_BYTES:
            raise ValueError(f"response is larger than {MAX_BYTES} bytes")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f"response is larger than {MAX_BYTES} bytes")
    return data.decode("utf-8")
