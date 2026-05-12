### PROVIDE THE LOGGER TO GET THE LOGS WHEN RUNNING THE PIPELINE ### 
import logging 
import os 
from pathlib import Path 
from datetime import datetime
import sys 

# FOLDER PATH # 
FOLDER_PATH = "logs"
os.makedirs(FOLDER_PATH, exist_ok=True)

# artifact name # 
LOG_NAME = f"log_{datetime.now().strftime(format="%d-%m-%Y_%H-%M-%S")}.log"

# full path # 
FULL_PATH = Path(os.path.join(FOLDER_PATH, LOG_NAME))


## LOGGING CONFIG ## 
logging.basicConfig(
    format="[Logger: %(name)s - Date: %(asctime)s - Module %(module)s - Importance: %(levelname)s - Message: %(message)s]",
    level=logging.INFO,
    handlers=[
        logging.FileHandler(FULL_PATH),
        logging.StreamHandler(sys.stdout)
    ]
)


## get the logger item ## 
logger = logging.getLogger()
