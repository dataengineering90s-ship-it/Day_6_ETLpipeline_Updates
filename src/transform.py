# -*- coding: utf-8 -*-
"""
Created on Wed Nov 27 09:18:00 2025

@author: sirin
"""

from utils import setup_logger
import logging

# Setup logger
setup_logger()
logger = logging.getLogger()

def clean_df(df):
    """
    Clean and transform the DataFrame.

    Steps:
    - Standardize column names
    - Remove duplicate rows

    Parameters:
    df (pd.DataFrame): Raw DataFrame

    Returns:
    pd.DataFrame: Cleaned DataFrame
    """
    logger.info("Cleaning step started")

    # Clean column names
    df.columns = [c.lower().strip().replace(" ", "_") for c in df.columns]
    
    # Remove duplicates
    before_shape = df.shape
    df = df.drop_duplicates()
    after_shape = df.shape

    logger.info("Removed duplicates. Shape before: %s, after: %s", before_shape, after_shape)
    logger.info("Cleaning step finished successfully")

    return df
