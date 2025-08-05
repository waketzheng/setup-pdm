import contextlib
import importlib
import os
import sys
import unittest

PACKAGE_MAP = {
    "3.9": "certifi",
    "3.10": "pytz",
    "3.11": "setuptools",
    "3.12": "six",
    "3.13": "urllib3",
    "3.14": "mypy_extensions",
}


class TestActionSuite(unittest.TestCase):
    @property
    def python_version(self) -> str:
        return "{}.{}".format(*sys.version_info)

    def test_check_python_version(self) -> None:
        self.assertEqual(
            self.python_version,
            ".".join(os.environ["PYTHON_VERSION"].split(".")[:2]),
        )

    def test_check_dependencies(self) -> None:
        required_package = PACKAGE_MAP[self.python_version]
        for package in PACKAGE_MAP.values():
            if package == required_package:
                importlib.import_module(package)
            else:
                with contextlib.suppress(ImportError):
                    print(importlib.import_module(package))
                self.assertRaises(
                    ModuleNotFoundError,
                    importlib.import_module,
                    package,
                )


if __name__ == "__main__":
    unittest.main()
