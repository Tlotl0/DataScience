import pandas as pd
import os
import sys

df = pd.read_csv("bank_marketing.csv", low_memory=False)
df.set_index('client_id', inplace = True)