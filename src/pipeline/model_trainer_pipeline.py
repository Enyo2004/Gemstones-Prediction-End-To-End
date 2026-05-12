# import the configuration manager # 
from src.config.configuration import ConfigurationManager

# import the component # 
from src.components.model_trainer import ModelTrainer


class ModelTrainerPipeline: 
    def __init__(self,):
        pass 


    def start_model_trainer(self,):

        ## CONFIG MANAGER ## 
        config = ConfigurationManager()

        # MODULE CONFIGURATION # 
        model_trainer_config = config.get_model_trainer_config()

        # THE OBJECT # 
        model_trainer = ModelTrainer(
            config=model_trainer_config
        )

        # START THE STEPS #  
        model_trainer.inititate_model_trainer()


