from setuptools import setup, find_packages

setup(
    name='sbom-utils',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['click>=8.1.0', 'requests>=2.28.0'],
    entry_points={
        'console_scripts': ['sbom-utils=sbom_utils.cli:main'],
    },
    author='Dominik Stocker',
    description='CycloneDX SBOM generation and validation utilities',
    python_requires='>=3.8',
)
