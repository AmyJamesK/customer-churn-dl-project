import pandas as pd 
import numpy as np 
from scikitlearn.model_selection import train_test_split
from tensorflow .keras.models import Sequetial
from scikitlearn.processing import standardscaler
from tensorflow.keras.layers import Dense
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.models import load_model