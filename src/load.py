import pandas as pd
from sqlalchemy import MetaData, Table, create_engine
from sqlalchemy.dialects.postgresql import insert
import sys
from config import Config
from utils import setup_logger

# Initialize logger
logger = setup_logger(__name__)

def create_database_engine():
    """
    Create a SQLAlchemy engine for connecting to the PostgreSQL database.

    Returns:
        engine: SQLAlchemy engine object.
    """
    try:
        engine = create_engine(Config.DATABASE_URL)
        return engine
    except Exception as e:
        logger.error(f"Error creating database engine: {e}")
        sys.exit(1)

def load_data_to_postgresql(df, table_name="weather_data"):
    """
    Load the DataFrame into a PostgreSQL database table.

    Parameters:
        df (pd.DataFrame): The DataFrame containing the transformed data.
        table_name (str): The name of the table to load the data into.
    """
    engine = create_database_engine()

    try:
        records = df.to_dict(orient="records")
        if not records:
            logger.info("No data to load into the table %s.", table_name)
            return

        with engine.begin() as connection:
            target_table = Table(table_name, MetaData(), autoload_with=connection)
            statement = insert(target_table).values(records)
            update_columns = {
                column: statement.excluded[column]
                for column in df.columns
                if column != "date"
            }
            if update_columns:
                statement = statement.on_conflict_do_update(
                    index_elements=[target_table.c.date],
                    set_=update_columns,
                )
            else:
                statement = statement.on_conflict_do_nothing(
                    index_elements=[target_table.c.date],
                )
            connection.execute(statement)
        logger.info(f"Data loaded into the table {table_name} successfully!")
    except Exception as e:
        logger.error(f"Error loading data to PostgreSQL: {e}")
        sys.exit(1)

def main():
    # Load the transformed data from the CSV file
    try:
        df = pd.read_csv("transformed_weather_data.csv")
    except FileNotFoundError:
        logger.error("Error: Transformed data file not found.")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        logger.error("Error: Transformed data file is empty.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error reading transformed data file: {e}")
        sys.exit(1)

    # Load the data into PostgreSQL
    load_data_to_postgresql(df, table_name="weather_data")

if __name__ == "__main__":
    main()
