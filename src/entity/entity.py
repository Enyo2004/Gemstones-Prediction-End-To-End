from dataclasses import dataclass 

from pathlib import Path 


# ENTITY DATA INGESTION # 
@dataclass 
class DataIngestionConfig: 
    train_dataset_url: Path 
    test_dataset_url: Path 
    artifact_dir: Path 


# ENTITY DATA VALIDATION # 
@dataclass 
class DataValidationConfig: 
    train_dataset_artifact: Path 
    test_dataset_artifact: Path 
    artifact_dir: Path 

    # schema class # to validate
    num_classes: int


# ENTITY DATA TRANSFORMATION # 
@dataclass
class DataTransformationConfig: 
    status_dir: Path
    train_dataset_dir: Path
    test_dataset_dir: Path
    train_dataset_artifact: Path
    test_dataset_artifact: Path
    validation_dataset_artifact: Path
    classes_artifact: Path 
    
    # params 
    batch_size: int
    label_mode: str
    image_size: int
    validation_split: float
    seed: int


## ENTITY MODEL TRAINER ## 
@dataclass 
class ModelTrainerConfig: 
    classes_dir: Path
    train_dataset_dir: Path 
    test_dataset_dir: Path
    trained_model_dir: Path 
    fine_tuned_model_artifact: Path 
    status_training_file: Path 
    data_transformation_status_dir: Path 

    # params 
    fine_tune: str
    initial_epoch: int 
    total_epochs: int
    batch_size: int


## ENTITY MODEL EVALUATION ## 
@dataclass 
class ModelEvaluationConfig: 
    data_transformation_validation_dataset_dir: Path
    model_trainer_status_training_file: Path
    model_trainer_data_transformation_status_dir: Path
    model_trainer_trained_model: Path
    model_trainer_fined_tuned_model: Path
    model_accuracy_val_dataset_artifact: Path
    
    # artifacts # 
    prediction_model_artifact: Path
    metrics_artifact: Path 

    # params # 
    mlflow_tracking: str

