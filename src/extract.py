# -*- coding: utf-8 -*-
"""
Created on Wed Nov 27 09:18:00 2025

@author: sirin
"""

import pandas as pd
from utils import setup_logger
import logging

# Setup logger
setup_logger()
logger = logging.getLogger()

def extract_csv(path):
    """
    Extract data from a CSV file.

    Parameters:
    path (str): Path to the CSV file.

    Returns:
    pd.DataFrame: Extracted DataFrame.
    """
    logger.info(f"Starting extraction from {path}")
    try:
        df = pd.read_csv(path)
        logger.info(f"Extraction completed successfully. {len(df)} rows loaded.")
        return df
    except Exception as e:
        logger.error(f"Error during CSV extraction: {e}")
        raise
