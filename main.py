from src.logging import logging
from src.components.dataingestion import DataIngestion
from src.exception import ProjectException
import sys

from src.components.dataingestion import DataIngestionArtifact
from src.components.dataingestion import DataIngestionConfig

if __name__ == "__main__":

    data_ingestion = DataIngestion()
    train_data_path, test_data_path = data_ingestion.initiate_data_ingestion()

    