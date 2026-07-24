import logging

import pandas as pd
from extract import extract_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def transform_data(df):
    """
    Apply transformations to the dataset.
    """

    logger.info("Starting data transformation.")

    df = df.copy()
    required_columns = ["sales","profit"]
    for column in required_columns:
        if column not in df.columns:
            logger.error(f"Missing required column: {column}")
            raise KeyError(f"Missing required column: {column}")


    try:
        # Create profit margin
        logger.info("Calculating profit margin.")
        df["profit_margin"] = (df["profit"] / df["sales"]) * 100

        # Replace infinite values caused by division by zero
        logger.info("Replacing infinite values.")
        df["profit_margin"] = df["profit_margin"].replace(
            [float("inf"), float("-inf")],
            0
        )

        # Fill missing values
        logger.info("Filling missing profit margin values.")
        df["profit_margin"] = df["profit_margin"].fillna(0)

        logger.info("Transformation completed.")

    except Exception as e:
        logger.exception(f"Error during data transformation: {e}")
        raise

    return df

if __name__ == "__main__":
    df= extract_data()
    transform_data(df)