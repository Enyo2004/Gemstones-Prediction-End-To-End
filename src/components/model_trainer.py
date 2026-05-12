# MODEL TRAINER COMPONENENT # 

from src.entity.entity import ModelTrainerConfig
import os 
from src.constants.logger import logger

import torch 
os.environ['KERAS_BACKEND'] = 'torch'

import keras 
logger.info(f"Backend used for training: {keras.backend.backend()}")


import tensorflow as tf 
from keras.losses import SparseCategoricalCrossentropy
from keras.optimizers import Adam 
import numpy as np

class ModelTrainer: 
    def __init__(self,
                 config=ModelTrainerConfig):
        
        self.config = config 

        ### DATA LOADING ### 
        logger.info(f"Loading train dataset")
        ## datasets ## 
        self.train_dataset = tf.data.Dataset.load(
            self.config.train_dataset_dir,
        ).prefetch(tf.data.AUTOTUNE)
        logger.info(f"Train dataset loaded")
        
        logger.info(f"Loading test dataset")
        self.test_dataset = tf.data.Dataset.load(
            self.config.test_dataset_dir,
        ).prefetch(tf.data.AUTOTUNE)
        logger.info(f"Test dataset loaded")

        logger.info(f"Loading classes array")
        ## classes ### 
        self.classes = np.load(
            self.config.classes_dir
        )   
        logger.info(f"Classes loaded")

    def inititate_model_trainer(self, ):
        ## load the model ## 
        trained_model = keras.models.load_model(
            self.config.trained_model_dir,
        )

        logger.info(f"Fine Tuning? : {self.config.fine_tune.lower()}")

        logger.info("Reading the Data transformation status")
        with open(self.config.data_transformation_status_dir, mode='r') as file: 
            data_val_file = file.read()
        logger.info(f"Data validation passed? : {data_val_file}")

        if self.config.fine_tune.lower() == 'yes' and data_val_file == "True":
            logger.info("fine tuning the model")

            # compile the model # 
            trained_model.compile(
                    loss=SparseCategoricalCrossentropy(),
                    optimizer=Adam(learning_rate=0.0001),
                    metrics=['accuracy']
            )

            logger.info(f"Training the model for {self.config.total_epochs - self.config.initial_epoch} epochs")
            # train the model # 
            trained_model.fit(
                    self.train_dataset, 
                    initial_epoch=self.config.initial_epoch,
                    epochs=self.config.total_epochs, # train for (epochs - initial_epoch) more epochs
                    batch_size=self.config.batch_size,
                    validation_batch_size=self.config.batch_size, 
                    validation_data=(self.test_dataset)
            )
            logger.info("Model trained successfully")

            logger.info("Saving model")
            # save the trained model # 
            trained_model.save(self.config.fine_tuned_model_artifact)

            logger.info(f"Model Saved to {self.config.fine_tuned_model_artifact}")

            with open(self.config.status_training_file, mode='w') as file: 
                file.write("True")
            
        elif data_val_file == "True": 
            logger.info("Using the trained model")
            with open(self.config.status_training_file, mode='w') as file: 
                file.write("False")

        else:
            logger.info("Data Validation Not passed, cannot load the model")
            return None    
            
        # try the model to see if loaded correctly 
        model_evaluation = trained_model.evaluate(
            self.test_dataset
        )
        
        if model_evaluation[1] > 0.5: 
            logger.info(f"Right model loaded, ready to use with accuracy of: {model_evaluation[1]}")
        else:
            logger.warning("Wrong model was loaded")


