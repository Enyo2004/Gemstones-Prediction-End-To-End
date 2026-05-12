## THE PIPELINE ## 

# configuration manager # 
from src.config.configuration import ConfigurationManager

# the component # 
from src.components.data_ingestion import DataIngestion


class DataIngestionPipeline: 
    def __init__(self):
        pass

    def start_data_ingestion(self):
        try: 
            config = ConfigurationManager()

            data_ingestion_config = config.get_data_ingestion_config()

            data_ingestion = DataIngestion(config=data_ingestion_config)

            data_ingestion.initiate_data_ingestion()        

        except Exception as e: 
            return e 
        
