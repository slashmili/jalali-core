from pathlib import Path

from setuptools import setup

README = Path(__file__).resolve().parent / "README.md"

setup(
    name='jalali_core',
    version='1.0.1',
    packages=['jalali_core', ],
    license='LGPL-2.1-or-later',
    license_files=['LICENSE'],
    platforms='any',
    author='Milad Rastian',
    author_email='eslashmili@gmail.com',
    description=("a Gregorian to Jalali and inverse date convertor"),
    long_description=README.read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    url="https://github.com/slashmili/jalali-core",
    python_requires=">=3.8",
    classifiers=[
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
)
