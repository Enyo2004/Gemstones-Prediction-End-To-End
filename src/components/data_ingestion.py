## DATA INGESTION COMPONENT ## 

import shutil 

from src.entity.entity import (DataIngestionConfig)
from src.constants.logger import logger

class DataIngestion: 
    def __init__(self,
                 config=DataIngestionConfig):
        
        self.config = config 

        self.datasets = {
            # KEY: source | VALUE: destination
            f"{self.config.train_dataset_url}": f"{self.config.artifact_dir}/train",
            f"{self.config.test_dataset_url}": f"{self.config.artifact_dir}/test",
        }

    
    def initiate_data_ingestion(self):
        
        for source, destination in self.datasets.items():
            logger.info(f"Source: {source} | Destination: {destination}")
            shutil.copytree(source, destination, dirs_exist_ok=True)
            logger.info(f"Copied files from {source} folder to {destination}")

