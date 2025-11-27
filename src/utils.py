# -*- coding: utf-8 -*-
"""
Created on Thu Nov 27 11:11:41 2025

@author: sirin
"""

import logging

def setup_logger():
    logging.basicConfig(
        filename="logs/etl.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
