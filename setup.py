from setuptools import setup, find_packages

setup(
    name="topas-file-generator",
    version="0.0.1",
    author="Samuel Ouellet and Francisco Berumen",
    author_email="samuel.ouellet.10@ulaval.ca",
    description="Generating TOPAS Monte Carlo code input files from templates",
    url="https://gitlab.chudequebec.ca/sam23/topasfilegenerator.git",
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "License :: OSI Approved :: GNU Affero General Public License v3.0",
        "Operating System :: OS Independent",
    ],
    license_files=('LICENSE.txt',),
    packages=find_packages(),
    install_requires=['dicom_sr_builder @ git+https://gitlab.chudequebec.ca/sam23/dicom-sr-builder.git',
                      'dicom_rt_context_extractor @ git+https://gitlab.chudequebec.ca/sam23/dicom_rt_context_extractor.git'],
    python_requires=">=3.8"
)
