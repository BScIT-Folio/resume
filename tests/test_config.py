import unittest
from pathlib import Path

from resume.config import ConfigError, Settings


class SettingsTest(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(Settings.from_environment({}), Settings())

    def test_values_come_from_the_environment(self):
        settings = Settings.from_environment({
            "RESUME_OUTPUT_DIR": "out", "RESUME_BROWSER": "chromium", "HOST": "0.0.0.0",
            "PORT": "9000", "LOG_LEVEL": "debug"})
        self.assertEqual(settings, Settings(Path("out"), "chromium", "0.0.0.0", 9000, "DEBUG"))

    def test_bad_values_are_refused(self):
        for env in ({"PORT": "web"}, {"PORT": "70000"}, {"LOG_LEVEL": "loud"}):
            with self.subTest(env), self.assertRaises(ConfigError):
                Settings.from_environment(env)
