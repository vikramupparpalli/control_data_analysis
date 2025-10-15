"""Python setup.py for control_data_analysis package"""
import io
import os
from setuptools import find_packages, setup


def read(*paths, **kwargs):
    """Read the contents of a text file safely.
    >>> read("control_data_analysis", "VERSION")
    '0.1.0'
    >>> read("README.md")
    ...
    """

    content = ""
    with io.open(
        os.path.join(os.path.dirname(__file__), *paths),
        encoding=kwargs.get("encoding", "utf8"),
    ) as open_file:
        content = open_file.read().strip()
    return content


def read_requirements(path):
    return [
        line.strip()
        for line in read(path).split("\n")
        if not line.startswith(('"', "#", "-", "git+"))
    ]


setup(
    name="control_data_analysis",
    version=read("control_data_analysis", "VERSION"),
    description="Awesome control_data_analysis created by vikramupparpalli",
    url="https://github.com/vikramupparpalli/control_data_analysis/",
    long_description=read("README.md"),
    long_description_content_type="text/markdown",
    author="vikramupparpalli",
    packages=find_packages(exclude=["tests", ".github"]),
    install_requires=read_requirements("requirements.txt"),
    entry_points={
        "console_scripts": ["control_data_analysis = control_data_analysis.__main__:main"]
    },
    extras_require={"test": read_requirements("requirements-test.txt")},
)
