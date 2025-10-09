"""Setup configuration for the CREW package."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="crew",
    version="0.1.0",
    author="Vivek Unify",
    description="CrewAI Development System for automated project generation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/vivek-unify/CREW",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Code Generators",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=[
        "crewai>=0.1.0",
        "python-dotenv>=1.0.0",
        "openai>=1.0.0",
        "anthropic>=0.7.0",
    ],
    entry_points={
        "console_scripts": [
            "crew=crew.main:main",
        ],
    },
)
