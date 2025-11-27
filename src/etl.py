# -*- coding: utf-8 -*-
"""
Created on Wed Nov 27 09:18:00 2025

@author: sirin
"""

from utils import setup_logger
import logging
from extract import extract_csv
from transform import clean_df
from load import load_to_db
import os

# Setup logger
setup_logger()
logger = logging.getLogger()

def run_etl():
    """
    Main ETL pipeline:
    1. Extract CSV
    2. Clean/transform data
    3. Load into PostgreSQL
    """
    try:
        logger.info("ETL pipeline started")

        # -----------------------------
        # 1. Extract
        # -----------------------------
        print("📥 Extracting...")
        csv_path = "data/sales.csv"  # update with your CSV path
        df = extract_csv(csv_path)

        # -----------------------------
        # 2. Transform
        # -----------------------------
        print("🧹 Transforming...")
        df_clean = clean_df(df)

        # -----------------------------
        # 3. Load
        # -----------------------------
        print("📤 Loading...")
        load_to_db(df_clean)

        logger.info("ETL pipeline finished successfully ✅")
        
        # Extra step : Save cleaned data to output folder
        output_folder = "output"
        os.makedirs(output_folder, exist_ok=True)
        output_file = os.path.join(output_folder, "cleaned_sales.csv")
        df_clean.to_csv(output_file, index=False)
        print(f"Cleaned data saved to {output_file}")

    except Exception as e:
        logger.error("ETL pipeline failed: %s", e)
        raise
    
    print("🎉 ETL pipeline completed successfully!")

if __name__ == "__main__":
    run_etl()
