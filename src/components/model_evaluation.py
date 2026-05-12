## MODEL EVALUATION COMPONENT ## 
from src.entity.entity import ModelEvaluationConfig

## import the libraries ## 
import os 
from pathlib import Path 
import keras 
import tensorflow as tf 

from dotenv import load_dotenv

import mlflow 
import dagshub
from uuid import uuid4
from src.constants.logger import logger


class ModelEvaluation: 
    def __init__(self, 
                 config=ModelEvaluationConfig):
        
        self.config = config 

        load_dotenv(override=True)

        logger.info(f"Reading files")
        with open(self.config.model_trainer_data_transformation_status_dir, mode='r') as file:
            self.data_validation_file = file.read()


        with open(self.config.model_trainer_status_training_file, mode='r') as file:
            self.status_trained_model = file.read()
        logger.info("Files readed successfully")


        ### load the model and the validation dataset ###
        logger.info("Loading validation dataset") 
        self.val_dataset = tf.data.Dataset.load(
            self.config.data_transformation_validation_dataset_dir, 
        )
        logger.info("Validation Dataset loaded")

        if self.data_validation_file == "True" and self.status_trained_model == "True": # if the data validation passed and the model is the fine tuned, load the fined tuned model 
            logger.info("Loading fine-tuned model")
            self.model = self.config.model_trainer_fined_tuned_model
            
        elif self.data_validation_file == "True" and self.status_trained_model == "False": # if the data validation passed and the model is not the fined tuned, laod the modal trained model
            logger.info("Loading Modal model")
            self.model = self.config.model_trainer_trained_model
        
        else: 
            return "Can't use a model"
        
        
        # load the model # 
        self.loaded_model = keras.models.load_model(
                self.model
        )

        logger.info(f"Saving final model to {self.config.prediction_model_artifact}")
        self.loaded_model.save(self.config.prediction_model_artifact)
        logger.info("Model saved")

        logger.info("Model loaded")

        # load the .env file variables # 
        logger.info("Loading dagshub variables")

        self.dagshub_repo = os.getenv("REPO_NAME")

        self.dagshub_owner = os.getenv("REPO_OWNER")

        logger.info(".env dagshbub variables loaded successfully")

        # initiate uuid # 
        self.uuid_identifier = uuid4()

    def inititate_model_evaluation(self,):
        
        dummy_eval = self.loaded_model.evaluate(self.val_dataset)

        logger.info(f"Model: {Path(self.model).name} has accuracy of {dummy_eval[1]}")

        ## TRACK IF MLFLOW ENABLED ## 

        mlflow_tracking = self.config.mlflow_tracking
        logger.info(f"MLFLOW enabled? : {mlflow_tracking}")

        if mlflow_tracking== "True": 

            logger.info("Loading to dagshub session")
            # start the session in dagshub # 
            dagshub.init(repo_name=self.dagshub_repo, repo_owner=self.dagshub_owner, mlflow=True, patch_mlflow=True)
            logger.info("Dagshub session loaded successfully")

            # provide uuid for run name # 
            logger.info(f"UUID Created: {self.uuid_identifier}")

            experiment = mlflow.set_experiment(experiment_name=f"Mlflow-Tracking-Gemstones-model")
            logger.info(f"Experiment name: {experiment.name} | Experiment id: {experiment.experiment_id}")

            with mlflow.start_run(run_name=f"Mlflow-Gemstone-Run-{self.uuid_identifier}"):
                # evaluate the model # 
                evaluation = self.loaded_model.evaluate(self.val_dataset)

                mlflow.log_metric(
                    "accuracy",
                    value=evaluation[1]
                )
                
                mlflow.log_metric(
                    "loss",
                    value=evaluation[0]
                )

                mlflow.keras.log_model(
                    name=f"Gemstones-Predictor-{self.uuid_identifier}",
                    model=self.loaded_model
                )

        else: # if not using mlflow (track the results in a .txt file)
            # evaluate the model # 
            logger.info("MLflow is not enabled, saving results in .txt file")
            evaluation = self.loaded_model.evaluate(self.val_dataset)

            # observability using a .txt file # 
            logger.info(f"Saving results in {self.config.metrics_artifact}")
            with open(self.config.metrics_artifact, mode="a") as file: 
                file.write(f"Model name: Gemstones-Predictor-{self.uuid_identifier}\n")
                file.write(f"Model's accuracy: {evaluation[1]}\n")
                file.write(f"Model's loss: {evaluation[0]}\n\n")

            logger.info(f"Saved results in {self.config.metrics_artifact}")
