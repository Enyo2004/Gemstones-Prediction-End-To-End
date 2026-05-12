## THE DATA VALIDATION PIPELINE ##

from src.config.configuration import ConfigurationManager
from src.components.data_validation import DataValidation

class DataValidationPipeline: 
    def __init__(self,):
        pass

    def start_data_validation(self,):
        try: 
            ## CONFIG MANAGER ## 
            config = ConfigurationManager()

            # START THE CONFIG # 
            data_validation_config = config.get_data_validation_config()

            # INSTANTIATE THE COMPONENT OBJECT #
            data_validation = DataValidation(data_validation_config)

            # START THE COMPONENT # 
            data_validation.initiate_data_validation()

        except Exception as e: 
            return e 
        

