import logging

from extract import extract_data
from transform import transform_data
from load import load_data


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("../logs/pipeline.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def run_pipeline():
    """
    Run the complete ETL pipeline.
    """

    try:
        logger.info("Starting ETL pipeline.")

        df = extract_data()
        logger.info("Extracted %s rows.", len(df))

        df = transform_data(df)
        logger.info("Transformed %s rows.", len(df))

        load_data(df)
        logger.info("Loaded %s rows into the database.", len(df))

        logger.info("ETL pipeline completed successfully.")

    except Exception:
        logger.exception("ETL pipeline failed.")
        raise


if __name__ == "__main__":
    run_pipeline()
