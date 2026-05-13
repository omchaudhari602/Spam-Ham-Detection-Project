import json
import sys
import os
from typing import Tuple
import pandas as pd
from pandas import DataFrame

# Project Imports (Ensure these are here!)
from src.entity.artifact_entity import DataIngestionArtifact, DataValidationArtifact
from src.entity.config_entity import DataValidationConfig
from src.exception import SpamhamException
from src.logger import logging
from src.utils.main_utils import MainUtils

class DataValidation:
    def __init__(self, 
                 data_ingestion_artifact: DataIngestionArtifact, 
                 data_validation_config: DataValidationConfig):
        
        self.data_ingestion_artifact = data_ingestion_artifact
        self.data_validation_config = data_validation_config
        self.utils = MainUtils()
        self._schema_config = self.utils.read_schema_config_file()

    # ... (rest of your methods)