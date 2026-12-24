import io
import unittest
import urllib.error
import urllib.request
from email.message import Message
from unittest import mock

import textkit
from textkit import web
from textkit.web import MAX_BYTES, fetch_text


class _Response(io.BytesIO):
    def __init__(self, body: bytes, headers: dict | None = None):
        super().__init__(body)
        self.headers = headers or {}
        self.read_sizes = []

    def read(self, size=-1):
        self.read_sizes.append(size)
        return super().read(size)


class _RedirectBody:
    """Like HTTPResponse: read() returns b"" after close()."""

    def __init__(self):
        self.closed = False
        self.bytes_read = 0

    def read(self, size=-1):
        data = b"" if self.closed else b"a" * (MAX_BYTES + 1)
        self.bytes_read += len(data)
        return data

    def close(self):
        self.closed = True


class FetchTextTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(web._opener, "open")
        self.open = patcher.start()
        self.addCleanup(patcher.stop)

    def _respond(self, body: bytes, headers: dict | None = None) -> _Response:
        self.open.return_value = _Response(body, headers)
        return self.open.return_value

    def test_returns_utf8_decoded_body_of_requested_url(self):
        self._respond("café".encode())
        self.assertEqual(fetch_text("https://example.com/page"), "café")
        self.assertEqual(self.open.call_args.args[0].full_url, "https://example.com/page")

    def test_scheme_is_case_insensitive(self):
        self._respond(b"ok")
        self.assertEqual(fetch_text("HTTPS://example.com/"), "ok")

    def test_non_https_urls_are_rejected_without_a_request(self):
        for url in (
            "http://example.com/",
            "ftp://example.com/a",
            "file:///etc/passwd",
            "//example.com/a",
            "example.com",
            "/relative/path",
            "https://",
            "https://:443/a",
            "",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                fetch_text(url)
        self.open.assert_not_called()

    def test_body_of_exactly_max_bytes_is_accepted_with_bounded_read(self):
        response = self._respond(b"a" * MAX_BYTES)
        self.assertEqual(MAX_BYTES, 1_048_576)
        self.assertEqual(len(fetch_text("https://example.com/")), MAX_BYTES)
        self.assertEqual(response.read_sizes, [MAX_BYTES + 1])

    def test_body_over_max_bytes_is_rejected(self):
        for headers in ({}, {"Content-Length": "5"}, {"Content-Length": "junk"}):
            self._respond(b"a" * (MAX_BYTES + 1), headers)
            with self.subTest(headers=headers), self.assertRaises(ValueError):
                fetch_text("https://example.com/")

    def test_large_content_length_is_rejected_before_reading(self):
        response = self._respond(b"small", {"Content-Length": str(MAX_BYTES + 1)})
        with self.assertRaises(ValueError):
            fetch_text("https://example.com/")
        self.assertEqual(response.read_sizes, [])

    def test_timeout_is_forwarded(self):
        self._respond(b"")
        fetch_text("https://example.com/", timeout=2.5)
        self.assertEqual(self.open.call_args.kwargs["timeout"], 2.5)

    def test_default_timeout_is_ten_seconds(self):
        self._respond(b"")
        fetch_text("https://example.com/")
        self.assertEqual(self.open.call_args.kwargs["timeout"], 10.0)

    def test_network_errors_propagate(self):
        for error in (TimeoutError(), urllib.error.URLError(TimeoutError())):
            self.open.side_effect = error
            with self.subTest(error=error), self.assertRaises(type(error)):
                fetch_text("https://example.com/")

    def test_invalid_utf8_raises(self):
        self._respond(b"\xff\xfe")
        with self.assertRaises(UnicodeDecodeError):
            fetch_text("https://example.com/")

    def test_exported_from_package(self):
        self.assertIs(textkit.fetch_text, fetch_text)
        self.assertIn("fetch_text", textkit.__all__)


class RedirectTests(unittest.TestCase):
    def _redirect(self, newurl: str):
        handler = next(
            h for h in web._opener.handlers if isinstance(h, urllib.request.HTTPRedirectHandler)
        )
        request = urllib.request.Request("https://example.com/")
        return handler.redirect_request(request, io.BytesIO(), 302, "Found", Message(), newurl)

    def test_redirect_body_is_never_read(self):
        handler = next(
            h for h in web._opener.handlers if isinstance(h, urllib.request.HTTPRedirectHandler)
        )
        request = urllib.request.Request("https://example.com/")
        request.timeout = 1.0
        headers = Message()
        headers["Location"] = "https://example.org/a"
        body = _RedirectBody()
        with mock.patch.object(handler, "parent", create=True) as parent:
            handler.http_error_302(request, body, 302, "Found", headers)
        self.assertEqual(body.bytes_read, 0)
        self.assertEqual(parent.open.call_args.args[0].full_url, "https://example.org/a")

    def test_https_redirect_is_followed(self):
        self.assertEqual(self._redirect("https://example.org/a").full_url, "https://example.org/a")

    def test_redirect_away_from_https_is_rejected(self):
        for url in ("http://example.com/", "ftp://example.com/a"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self._redirect(url)


if __name__ == "__main__":
    unittest.main()
