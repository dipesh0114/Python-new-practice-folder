'''
The setuo.py file is an essential part of packaging and distributing
python projects. It is used by setuptools 
(or distutils in older versions) to define the configuration of 
your project, such as its metadata, dependencies and more. The setup.py file typically contains a call to the setup() function,
which takes various arguments to specify the details of your project.
'''

from setuptools import setup, find_packages
from typing import List 

def get_requirements()->List[str]:

    """ 
    This function will return the list of requirements 
    """

    requirement_lst:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            #read lines from the file
            lines = file.readlines()
            #process each line in the requirements.txt file
            for line in lines:
                requirement = line.strip()
                #ignore empty lines and -e .
                if requirement and requirement!= '-e .': # -e is running the setup.py file in editable mode, which is not a requirement for the project
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt file not found.")

    return requirement_lst    


setup(
    name='sample_project',
    version='0.0.1',
    packages=find_packages(),
    install_requires=get_requirements()
)