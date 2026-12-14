"""Tests for the application endpoints and host IP detection."""

import unittest
from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

import main


class EndpointTests(unittest.TestCase):
    """Verify the public HTTP responses."""

    @patch("main.get_host_ip", return_value="192.0.2.10")
    def test_root_and_favicon(self, mock_ip: MagicMock) -> None:
        """Return the greeting and an empty favicon response."""
        with TestClient(main.app) as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), {"message": "Hello, Uday!", "host_ip": "192.0.2.10"})

            favicon = client.get("/favicon.ico")
            self.assertEqual(favicon.status_code, 204)
            self.assertEqual(favicon.content, b"")
        self.assertGreaterEqual(mock_ip.call_count, 2)

    @patch("main.get_host_ip", return_value="192.0.2.10")
    def test_unknown_route(self, mock_ip: MagicMock) -> None:
        """Return a not-found response for unknown paths."""
        with TestClient(main.app) as client:
            self.assertEqual(client.get("/missing").status_code, 404)


class HostIPTests(unittest.TestCase):
    """Verify IP discovery and hostname fallback."""

    @patch("main.socket.socket")
    def test_outbound_address(self, mock_socket: MagicMock) -> None:
        """Use the address of the outbound socket."""
        connection = mock_socket.return_value.__enter__.return_value
        connection.getsockname.return_value = ("192.0.2.10", 1234)
        self.assertEqual(main.get_host_ip(), "192.0.2.10")

    @patch("main.socket.gethostbyname", return_value="192.0.2.11")
    @patch("main.socket.gethostname", return_value="example-host")
    @patch("main.socket.socket")
    def test_hostname_fallback(
        self, mock_socket: MagicMock, mock_hostname: MagicMock, mock_resolve: MagicMock
    ) -> None:
        """Resolve the hostname when the outbound socket cannot connect."""
        mock_socket.return_value.__enter__.return_value.connect.side_effect = OSError("network unavailable")
        self.assertEqual(main.get_host_ip(), "192.0.2.11")
        mock_hostname.assert_called_once_with()
        mock_resolve.assert_called_once_with("example-host")


if __name__ == "__main__":
    unittest.main()
