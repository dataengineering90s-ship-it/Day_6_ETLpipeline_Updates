# -*- coding: utf-8 -*-
"""
Created on Wed Nov 27 09:18:00 2025

@author: sirin
"""

from dotenv import load_dotenv
import os
import logging
from utils import setup_logger
import psycopg2

# Setup logger
setup_logger()
logger = logging.getLogger()

# Load environment variables
load_dotenv()  # loads .env from project folder

def load_to_db(df):
    """
    Load the DataFrame into PostgreSQL.
    Uses UPSERT to update existing rows based on 'order_id'.
    Logs each step to etl.log
    """
    logger.info("Load step started")
    
    # Read DB credentials
    db_user = os.getenv("DB_USER")
    db_pass = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_name = os.getenv("DB_NAME")
    
    try:
        # Connect to PostgreSQL
        conn = psycopg2.connect(
            dbname=db_name,
            user=db_user,
            password=db_pass,
            host=db_host,
            port=5432
        )
        cursor = conn.cursor()
        logger.info("Database connection established")
        
        # Create table if it doesn't exist
        create_table_query = """
        CREATE TABLE IF NOT EXISTS sales (
            order_id INT PRIMARY KEY,
            product VARCHAR(255),
            quantity INT,
            total_price NUMERIC,
            order_date DATE
        );
        """
        cursor.execute(create_table_query)
        logger.info("Ensured 'sales' table exists")

        # UPSERT query
        upsert_query = """
        INSERT INTO sales (order_id, product, quantity, total_price, order_date)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (order_id)
        DO UPDATE SET
            product = EXCLUDED.product,
            quantity = EXCLUDED.quantity,
            total_price = EXCLUDED.total_price,
            order_date = EXCLUDED.order_date;
        """
        
        # Insert/update rows
        for _, row in df.iterrows():
            cursor.execute(
                upsert_query,
                (
                    row['order_id'], 
                    row['product'], 
                    row['quantity'], 
                    row['total_price'], 
                    row['order_date']
                )
            )
        
        conn.commit()
        logger.info("%s rows inserted/updated successfully", len(df))

    except Exception as e:
        logger.error("Error during loading: %s", e)
        conn.rollback()  # <-- Explicit rollback
        raise
    finally:
        cursor.close()
        conn.close()
        logger.info("Database connection closed")
        logger.info("Load step finished successfully")
