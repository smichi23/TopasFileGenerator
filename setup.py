from setuptools import setup, find_packages

setup(
    name="topas-file-generator",
    version="0.0.1",
    author="Samuel Ouellet",
    author_email="samuel.ouellet.10@ulaval.ca",
    description="Generating clean and self sustainable dose data from MC code output",
    url="https://gitlab.chudequebec.ca/sam23/topasfilegenerator.git",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(),
    # install_requires=['dicompyler-core', "grpm-uid"],
    python_requires=">=3.8",
)
