import logging
import zipfile
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Type

import pandas as pd

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataIngestor(ABC):
    @abstractmethod
    def ingest(self, filepath: Path) -> pd.DataFrame:
        """Abstract method to ingest data from the appropriate file."""
        pass


class ZipIngestor(DataIngestor):
    def ingest(self, filepath: Path) -> pd.DataFrame:
        """Extracts a .zip file and returns the content as a pandas dataframe."""

        if filepath.suffix != ".zip":
            raise ValueError(f"Expected .zip file, got {filepath.suffix}")

        try:
            with zipfile.ZipFile(filepath, "r") as zip_ref:
                # Find csv files inside the ziip
                csv_files = [f for f in zip_ref.namelist() if f.endswith(".csv")]

                if not csv_files:
                    raise FileNotFoundError(f"No CSV found inside {filepath.name}")
                if len(csv_files) > 1:
                    raise ValueError(
                        f"Multiple CSVs found in {filepath.name}. Ambiguous source."
                    )

                with zip_ref.open(csv_files[0]) as file:
                    logger.info(f"Ingesting {csv_files[0]} from {filepath.name}")
                    return pd.read_csv(file)

        except zipfile.BadZipFile:
            logger.error(f"File {filepath} is not a valid zip file.")
            raise


class CSVIngestor(DataIngestor):
    def ingest(self, filepath: Path) -> pd.DataFrame:
        return pd.read_csv(filepath)


class DataIngestorFactory:
    """Factory using a registry pattern."""

    _ingestors: Dict[str, Type[DataIngestor]] = {
        ".zip": ZipIngestor,
        ".csv": CSVIngestor,
    }

    @classmethod
    def get_data_ingestor(cls, extension: str) -> DataIngestor:
        """Returns an instance of the appropriate DataIngestor."""
        ingestor_class = cls._ingestors.get(extension.lower())
        if not ingestor_class:
            raise ValueError(f"No ingestor registered for {extension}")

        return ingestor_class()


# Use case

if __name__ == "__main__":
    #     file_to_process = Path("./data/archive.zip")

    #     try:
    #         ingestor = DataIngestorFactory.get_data_ingestor(file_to_process.suffix)
    #         df = ingestor.ingest(file_to_process)
    #         print(df.head())
    #     except Exception as e:
    #         logger.error(f"Failed to ingest data: {e}")
    pass
