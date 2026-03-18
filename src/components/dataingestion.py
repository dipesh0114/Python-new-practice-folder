import os 
import sys 
import src.logging as logging
from src.exception import ProjectException
import pandas as pd
from sklearn.model_selection import train_test_split
from dataclasses import dataclass

@dataclass
class DataIngestionConfig:
    def __init__(self, train_data_path:str, test_data_path:str, raw_data_path:str):
        self.train_data_path = train_data_path
        self.test_data_path = test_data_path
        self.raw_data_path = raw_data_path
@dataclass
class DataIngestionArtifact:
    raw_data_path:str=os.pathjoin("raw_file","data.csv")
    train_data_path:str=os.path.join("artifacts","train.csv")
    test_data_path:str=os.path.join("artifacts","test.csv")
    valid_data_path:str=os.path.join("artifacts","valid.csv")

class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()
        self.artifact_config = DataIngestionArtifact()

    def initiate_data_ingestion(self)->DataIngestionArtifact:
        logging.info("Entered the data ingestion method or component")
        try:
            df = pd.read_csv('notebook/data.csv')
            logging.info("Read the dataset as dataframe")

            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)
            os.makedirs(os.path.dirname(self.artifact_config.train_data_path), exist_ok=True)

            df.to_csv(self.ingestion_config.raw_data_path, index=False, header=True)

            logging.info("Train test split initiated")
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)

            train_set.to_csv(self.artifact_config.train_data_path, index=False, header=True)
            test_set.to_csv(self.artifact_config.test_data_path, index=False, header=True)

            logging.info("Ingestion of the data is completed")

            return (
                self.artifact_config.train_data_path,
                self.artifact_config.test_data_path
            )

        except Exception as e:
            raise ProjectException(e, sys)
