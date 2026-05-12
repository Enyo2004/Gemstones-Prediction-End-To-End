## DATA VALIDATION COMPONENT ## 

import os 
from pathlib import Path  
from src.entity.entity import DataValidationConfig

from src.constants.logger import logger

class DataValidation: 
    def __init__(self,
                config=DataValidationConfig):
        
        self.config = config 
        self.artifacts = [self.config.train_dataset_artifact, self.config.test_dataset_artifact]
        self.validation_classes = {}
        self.num_classes = 0 

    def initiate_data_validation(self):
        
        for dataset in self.artifacts: # iterate throught each dataset 
            for _ , _, filename in os.walk(dataset): 
                if len(filename) > 0:  # if the filename is not empty count it as a class
                  self.num_classes += 1 # sum up when there is an image 

            self.validation_classes[f"{Path(dataset).name}_set"] = self.num_classes # save the class count in a dictionary per class
            self.num_classes = 0 # restart the counter per dataset 

            
            # validate if the dataset has the right amount of classes per dataset 
            if self.validation_classes[f"{Path(dataset).name}_set"] == self.config.num_classes:
                status_txt = "True" 
            else: 
                status_txt = "False" 

        logger.info(f"Status Passed ?: {status_txt}")
        logger.info(f"Saving status of the schema to {self.config.artifact_dir}")
        # write the status into the file 
        with open(self.config.artifact_dir, mode='w') as file: 
            file.write(status_txt)

        logger.info(f"Status saved to {self.config.artifact_dir}")

