import logging
import sqlite3

from extract import extract_data
from transform import transform_data


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def load_data(df):
    """
    Load the transformed DataFrame into a SQLite database.
    """

    logger.info("Starting data load.")

    try:
        with sqlite3.connect("../data/superstore.db") as connection:
            df.to_sql(
                "superstore",
                connection,
                if_exists="replace",
                index=False
            )

        logger.info("Data loaded successfully into SQLite.")

    except Exception as e:
        logger.exception(f"Error during data loading: {e}")
        raise


if __name__ == "__main__":
    df = extract_data()
    df = transform_data(df)
    load_data(df)