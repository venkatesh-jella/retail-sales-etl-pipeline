import logging
from pathlib import Path

import pandas as pd


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def extract_data():
    """
    Extract data from the processed CSV file.
    """

    data_path = Path("../data/processed/superstore_processed.csv")

    logger.info("Starting data extraction.")

    if not data_path.exists():
        logger.error(f"File not found: {data_path}")
        raise FileNotFoundError(f"File not found: {data_path}")

    try:
        df = pd.read_csv(data_path)

        logger.info("Data extracted successfully.")
        logger.info(f"Rows: {df.shape[0]}")
        logger.info(f"Columns: {df.shape[1]}")

        return df

    except Exception as e:
        logger.exception(f"Error while extracting data: {e}")
        raise


if __name__ == "__main__":
    extract_data()