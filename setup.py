from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="py-ssh-client",
    version="0.1.0",
    author="Rega Mullen",
    author_email="your-email@example.com",
    description="A clean Python SSH client for command execution and file transfer",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/RegaVMullen/py-ssh-client",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "paramiko>=3.0.0",
        "click>=8.0.0",
        "pydantic>=2.0.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "ssh-client=ssh_client.cli:main",
        ],
    },
)
