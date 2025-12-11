
#setup.py -  For managing essential packaging and distributing python project packages
# Also to configure the project, metadat, dependencies
import setuptools
from setuptools import find_packages,setup
from typing import List

hypen_e="-e ."
def get_packages()-> List:
    #this function will returns the list of packages
    packagesList:List[str]=[]
    try:
        with open("packages.txt","r") as file:
            #reading lines in the .txt file
            lines =file.readlines()
            for line in lines:
                package=line.strip()
                #Ignoring hypen
                if package and package!= hypen_e:
                    packagesList.append(package)
    except FileNotFoundError:
        print("packages.txt file not found")
    
    return packagesList

setup(
    name="MedicalRAGProject",
    version="0.0.1",
    author="Amogh",
    author_email="amoghmath2000@gmail.com",
packages=find_packages(),
install_requires = get_packages()
)
