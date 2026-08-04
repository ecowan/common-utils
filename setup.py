from setuptools import setup, find_packages
setup(name="common-utils", version="1.2.0", package_dir={"": "src"},
      packages=find_packages(where="src"), python_requires=">=3.9,<3.12",
      install_requires=["pydantic==1.10.2", "python-dateutil==2.8.2"])
