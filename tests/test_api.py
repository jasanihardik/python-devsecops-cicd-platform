"""Tests for the API contract and deployment metadata validation."""
import os
import unittest
from unittest.mock import patch

from httpx import ASGITransport, AsyncClient

from app.config import Settings
from app.main import create_app


class TestBuildAPI(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.settings = Settings("0.1.0", "a1b2c3d", "test")
        self.app = create_app(self.settings)
        # ASGITransport does not start the app lifespan by itself.
        await self.enterAsyncContext(self.app.router.lifespan_context(self.app))
        self.client = await self.enterAsyncContext(AsyncClient(
            transport=ASGITransport(app=self.app), base_url="http://testserver"
        ))

    async def test_health(self) -> None:
        response = await self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    async def test_ready_after_startup(self) -> None:
        self.assertEqual((await self.client.get("/readyz")).json(), {"status": "ready"})

    async def test_not_ready_returns_503(self) -> None:
        self.app.state.ready = False
        response = await self.client.get("/readyz")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready"})

    async def test_build_metadata(self) -> None:
        response = await self.client.get("/api/v1/build")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "version": "0.1.0", "commit": "a1b2c3d", "environment": "test"
        })
        self.assertEqual(response.headers["cache-control"], "no-store")

    async def test_secret_not_exposed(self) -> None:
        with patch.dict(os.environ, {"EXAMPLE_SECRET": "sentinel-private-value"}):
            response = await self.client.get("/api/v1/build")
        self.assertNotIn("sentinel-private-value", response.text)
        self.assertEqual(set(response.json()), {"version", "commit", "environment"})

    async def test_unknown_endpoint(self) -> None:
        self.assertEqual((await self.client.get("/missing")).status_code, 404)


class TestSettings(unittest.TestCase):
    def test_local_defaults(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(Settings.from_env(), Settings())

    def test_from_environment(self) -> None:
        with patch.dict(os.environ, {
            "APP_VERSION": "1.2.3", "BUILD_SHA": "abcdef12345", "APP_ENV": "staging"
        }, clear=True):
            self.assertEqual(Settings.from_env(), Settings("1.2.3", "abcdef12345", "staging"))

    def test_invalid_values_fail(self) -> None:
        for kwargs in (
            {"version": "not-a-version"},
            {"commit": "unknown"},
            {"environment": "invalid"},
            {"commit": "local", "environment": "production"},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                Settings(**kwargs)


if __name__ == "__main__":
    unittest.main()
