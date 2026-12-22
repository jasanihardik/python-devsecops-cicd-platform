import unittest

from app.config import Settings


class TestReleasePolicy(unittest.TestCase):

    def test_staging_requires_real_commit(self):
        with self.assertRaises(ValueError):
            Settings(
                version="1.0.0",
                commit="local",
                environment="staging"
            )