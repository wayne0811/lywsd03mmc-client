from pathlib import Path

import setuptools


root = Path(__file__).parent
with (root / "Readme.md").open(encoding="utf-8") as readme_file:
    long_description = readme_file.read()

setuptools.setup(
    name="lywsd03mmc-client",
    version="0.1.0",
    description="Python client for Xiaomi LYWSD03MMC temperature and humidity sensors",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=setuptools.find_packages(),
    python_requires=">=3.10,<3.15",
    install_requires=["bleak==3.1.0", "async-to-sync==0.2.3"],
    entry_points={
        "console_scripts": [
            "lywsd03mmc=lywsd03mmc.cli:main",
        ],
    },
)
