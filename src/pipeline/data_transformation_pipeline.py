# import the configuration manager # 
from src.config.configuration import ConfigurationManager

# import the component # 
from src.components.data_transformation import DataTransformation


class DataTransformationPipeline: 
    def __init__(self,):
        pass 


    def start_data_transformation(self,):

        ## CONFIG MANAGER ## 
        config = ConfigurationManager()

        # MODULE CONFIGURATION # 
        data_transformation_config = config.get_data_transformation_config()

        # THE OBJECT # 
        data_transformation = DataTransformation(
            config=data_transformation_config
        )

        # START THE STEPS #  
        data_transformation.initiate_data_transformation()
