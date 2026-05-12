"""UTILITY FUNCTIONS FOR THE PROJECT"""
import yaml 
from box import ConfigBox 

import os
from pathlib import Path
from typing import List

# FOR THE LOGGING INFO # 
from src.constants.logger import logger


## READ YAML FILES ## 
def read_yaml(pathfile:str):
    """Function to read a yaml file and convert the dictionary into ConfigBox type"""
    # read the file 
    try:
        with open(pathfile, mode='r') as file:
            yaml_file = yaml.safe_load(file)

            config_box_file = ConfigBox(yaml_file)

        logger.info(f"Returning file: {pathfile}")
        # return the box config file
        return config_box_file
    
    except FileNotFoundError as f: 
        logger.critical(f"File {pathfile} not found")
        return f"File {pathfile} not found"
    
    except Exception as e:
        logger.critical(e)
        return e
    


## CREATE DIRECTORIES ## 
# function to make directories 
def create_directories(directories:List[str]):
    """Create the directories"""
    for directory in directories:
        
        # create the Path object 
        pathfile = Path(directory)

        try:
            # when directory contains a file 
            if "." in pathfile.name:
                logger.info(f"File '{pathfile.name}' in directory '{pathfile.parent}' created")
                os.makedirs(pathfile.parent, exist_ok=True)
                pathfile.touch()
            # when it is just a directory 
            else: 
                logger.info(f"Directory '{pathfile}' created")
                os.makedirs(pathfile, exist_ok=True)
        
        except Exception as e:
            print(e)
            return e
            


## SAVING FILES ## 
def create_file(directory:str, filename:str) -> Path:
    """Create a file and return the file path"""
    try:
        filepath = Path(os.path.join(directory, filename))

        filepath.touch(exist_ok=True)
        logger.info(f"File at {filepath} created")

        return filepath
    except FileNotFoundError as f:
        logger.critical(f"Filepath '{filepath.parent}' does not exist | File '{filepath.name}' cannot be created")
        return f 
    
    except Exception as e:
        print(e)
        return e