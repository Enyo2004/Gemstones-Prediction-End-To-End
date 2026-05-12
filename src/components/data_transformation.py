## DATA TRANSFORMATION COMPONENT ## 

from keras.utils import image_dataset_from_directory
import numpy as np 

from src.entity.entity import DataTransformationConfig

from src.constants.logger import logger

class DataTransformation:
    def __init__(self, 
                 config=DataTransformationConfig):
        

        self.config = config

        # get the datasets  

        ## TRAIN AND VALIDATION DATASETS ## 
        self.train_dataset, self.validation_dataset = image_dataset_from_directory(
                directory=self.config.train_dataset_dir,
                # params 
                label_mode=self.config.label_mode,
                batch_size=self.config.batch_size,
                image_size=(self.config.image_size, self.config.image_size),
                shuffle=True,

                # validation split 
                subset='both',
                validation_split=self.config.validation_split,

                seed=self.config.seed,
            )
        
        ## TEST DATASET ## 
        self.test_dataset = image_dataset_from_directory(
            directory=self.config.test_dataset_dir,
            # params 
            label_mode=self.config.label_mode,
            batch_size=self.config.batch_size,
            image_size=(self.config.image_size, self.config.image_size),
        )

        ## GET THE CLASS NAMES ## 
        # convert them into numpy array to save
        self.class_names = np.array(self.test_dataset.class_names)


    def initiate_data_transformation(self): 

        with open(self.config.status_dir, mode='r') as file: 
            status_txt_file = file.read()

        if status_txt_file == 'True': 
            # save the classes in the numpy file 
            logger.info("Saving the class names")

            np.save(
                    file=self.config.classes_artifact,
                    arr=self.class_names
                )
            
            logger.info("Class names saved successfully")

            logger.info("Saving Datasets")
            ## save the datasets to the directory 
            self.train_dataset.save(self.config.train_dataset_artifact)
            logger.info(f"Train dataset saved successfully to: {self.config.train_dataset_artifact}")

            self.test_dataset.save(self.config.test_dataset_artifact)
            logger.info(f"Test dataset saved successfully to: {self.config.test_dataset_artifact}")

            self.validation_dataset.save(self.config.validation_dataset_artifact)
            logger.info(f"Validation dataset saved successfully to: {self.config.validation_dataset_artifact}")

        else:
            logger.warning(f"Cannot save the datasets | Status = {status_txt_file}" )
            return f"Cannot save the datasets | Status = {status_txt_file}"            
