import pandas as pd
import os
import sys

import getRCCounter as rcc

#counts the number of rows for each combination of column values excluding the final column in
df = pd.read_csv("bank_marketing.csv", low_memory=False)
df.set_index('client_id', inplace=True)
sys.path.append(os.getcwd() + "/Pandas")

rcc.getRCCounter(df, ['job', 'marital', 'education', 'credit_default'])
