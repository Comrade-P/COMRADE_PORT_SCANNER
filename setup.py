from setuptools import setup, find_packages

setup(
    name="comrade-port-scanner",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pyfiglet",
        "colorama"
    ],
    entry_points={
        "console_scripts": [
            "comrade_port_scanner=comrade_port_scanner.cli:main",
        ],
    },
)

