"""
Flask Backend API for House Price Prediction
"""
import json
import logging
import os
from typing import Dict, Any

import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from zenml import Model
from sklearn.pipeline import Pipeline

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Init