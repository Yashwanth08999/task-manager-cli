[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "task-manager-cli"
version = "1.0.0"
description = "A simple command-line task manager built with Python."
readme = "README.md"
requires-python = ">=3.10"
authors = [
    {name = "Your Name"}
]
dependencies = []

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]