### TEST THE PIPELINE ### 
from src.pipeline.data_ingestion_pipeline import DataIngestionPipeline
from src.pipeline.data_validation_pipeline import DataValidationPipeline
from src.pipeline.data_transformation_pipeline import DataTransformationPipeline
from src.pipeline.model_trainer_pipeline import ModelTrainerPipeline
from src.pipeline.model_evaluation_pipeline import ModelEvaluationPipeline

from src.constants.logger import logger

class CompletePipeline:
    def __init__(self,):
        pass 

    def start_pipeline(self,):
        try:
            '''DATA INGESTION'''
            STAGE_NAME = "DATA INGESTION"
            logger.info(f"STARTING {STAGE_NAME}")
            data_ingestion_pipeline = DataIngestionPipeline()

            data_ingestion_pipeline.start_data_ingestion()
            logger.info(f"{STAGE_NAME} FINISHED")

            '''DATA VALIDATION'''
            STAGE_NAME = "DATA VALIDATION"
            logger.info(f"STARTING {STAGE_NAME}")
            data_validation_pipeline = DataValidationPipeline()

            data_validation_pipeline.start_data_validation()
            logger.info(f"{STAGE_NAME} FINISHED")

            '''DATA TRANSFORMATION'''
            STAGE_NAME = "DATA TRANSFORMATION"
            logger.info(f"STARTING {STAGE_NAME}")
            data_validation_pipeline = DataTransformationPipeline()

            data_validation_pipeline.start_data_transformation()
            logger.info(f"{STAGE_NAME} FINISHED")

            '''MODEL TRAINER'''
            STAGE_NAME = "MODEL TRAINER"
            logger.info(f"STARTING {STAGE_NAME}")
            model_trainer_pipeline = ModelTrainerPipeline()

            model_trainer_pipeline.start_model_trainer()
            logger.info(f"{STAGE_NAME} FINISHED")
            
            '''MODEL EVALUATION'''
            STAGE_NAME = "MODEL EVALUATION"
            logger.info(f"STARTING {STAGE_NAME}")
            model_evaluation_pipeline = ModelEvaluationPipeline()

            model_evaluation_pipeline.start_model_evaluation()
            logger.info(f"{STAGE_NAME} FINISHED")
            
        except Exception as e: 
            raise e 

