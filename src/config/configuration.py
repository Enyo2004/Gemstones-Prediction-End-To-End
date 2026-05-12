## CONFIGURATION MANAGER ## 

## imports ## 
from src.constants import *
from src.utils.utils import create_directories, read_yaml
from src.constants.logger import logger


## ENTITY IMPORTS ## 
from src.entity.entity import (DataIngestionConfig,
                               DataValidationConfig,
                               DataTransformationConfig,
                               ModelTrainerConfig,
                               ModelEvaluationConfig)

class ConfigurationManager: 
    
    def __init__(self, 
                 config=CONFIG_YAML,
                 schema=SCHEMA_YAML,
                 params=PARAMS_YAML):

        
        self.config = read_yaml(config)
        self.schema = read_yaml(schema)
        self.params = read_yaml(params)
        
        create_directories([self.config.artifact_root])
        logger.info(f"Directory '{self.config.artifact_root}' created")

    # get the data ingestion config # 
    def get_data_ingestion_config(self,) -> DataIngestionConfig:
        
        ingestion_config = self.config.data_ingestion 

        create_directories([ingestion_config.artifact_dir])


        create_directories([f"{ingestion_config.artifact_dir}/train"])
        create_directories([f"{ingestion_config.artifact_dir}/test"])
        
        logger.info(f"Directory '{ingestion_config.artifact_dir}' created")

        data_ingestion_config = DataIngestionConfig(
            train_dataset_url=ingestion_config.train_dataset_url,
            test_dataset_url=ingestion_config.test_dataset_url,
            artifact_dir=ingestion_config.artifact_dir,
        )

        return data_ingestion_config

    def get_data_validation_config(self) -> DataValidationConfig: 
        config = self.config.data_validation
        schema = self.schema

        create_directories([config.artifact_dir])
        
        # return the artifact 
        data_validation_artifact = DataValidationConfig(
            train_dataset_artifact=config.train_dataset_artifact,
            test_dataset_artifact=config.test_dataset_artifact,
            artifact_dir=config.artifact_dir,
            num_classes=schema.num_classes,
        )

        return data_validation_artifact
        

    def get_data_transformation_config(self, ) -> DataTransformationConfig: 

        config = self.config.data_transformation 

        params = self.params.data_transformation

        create_directories([config.train_dataset_artifact,
                            config.test_dataset_artifact,
                            config.validation_dataset_artifact,
                            config.classes_artifact])
        

        # return the data transformation artifact 

        data_transformation_artifact = DataTransformationConfig(
            status_dir=config.status_dir,
            train_dataset_dir=config.train_dataset_dir,
            test_dataset_dir=config.test_dataset_dir,
            
            train_dataset_artifact=config.train_dataset_artifact,
            test_dataset_artifact=config.test_dataset_artifact,
            validation_dataset_artifact=config.validation_dataset_artifact,
            classes_artifact=config.classes_artifact,

            batch_size=params.batch_size,
            label_mode=params.label_mode,
            image_size=params.image_size,
            validation_split=params.validation_split ,
            seed=params.seed ,

        )

        return data_transformation_artifact


    def get_model_trainer_config(self) -> ModelTrainerConfig:
        config = self.config.model_trainer
        params = self.params.model_trainer

        create_directories([config.fine_tuned_model_artifact])

        model_trainer_artifact = ModelTrainerConfig(
            classes_dir=config.classes_dir,
            train_dataset_dir=config.train_dataset_dir,
            test_dataset_dir=config.test_dataset_dir, 
            trained_model_dir=config.trained_model_dir,
            fine_tuned_model_artifact=config.fine_tuned_model_artifact,
            status_training_file=config.status_training_file,
            data_transformation_status_dir=config.data_transformation_status_dir, 

            fine_tune=params.fine_tune,    
            initial_epoch=params.initial_epoch,
            total_epochs=params.total_epochs,
            batch_size=params.batch_size,
        )
        
        return model_trainer_artifact
    

    def get_model_evaluation_config(self,) -> ModelEvaluationConfig:
        config = self.config.model_evaluation
        params = self.params.model_evaluation

        create_directories([config.prediction_model_artifact, config.metrics_artifact])

        # return the model evaluation configuration # 
        model_evaluation_config = ModelEvaluationConfig(
            data_transformation_validation_dataset_dir=config.data_transformation_validation_dataset_dir,
            model_trainer_status_training_file=config.model_trainer_status_training_file,
            model_trainer_data_transformation_status_dir=config.model_trainer_data_transformation_status_dir,
            model_trainer_trained_model=config.model_trainer_trained_model,
            model_trainer_fined_tuned_model=config.model_trainer_fined_tuned_model,
            model_accuracy_val_dataset_artifact=config.model_accuracy_val_dataset_artifact,
            prediction_model_artifact=config.prediction_model_artifact,
            metrics_artifact=config.metrics_artifact,

            # params #
            mlflow_tracking=params.mlflow_tracking,
        )

        return model_evaluation_config