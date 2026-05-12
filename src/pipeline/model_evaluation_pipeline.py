# import the configuration manager # 
from src.config.configuration import ConfigurationManager

# import the component # 
from src.components.model_evaluation import ModelEvaluation


class ModelEvaluationPipeline: 
    def __init__(self,):
        pass 

    def start_model_evaluation(self,):

        ## CONFIG MANAGER ## 
        config = ConfigurationManager()

        # MODULE CONFIGURATION # 
        model_evaluation_config = config.get_model_evaluation_config()

        # THE OBJECT # 
        model_evaluation = ModelEvaluation(
            config=model_evaluation_config
        )

        # START THE STEPS #  
        model_evaluation.inititate_model_evaluation()



