#function counts the number of rows for each combination of column values
import pandas as pd

def getRCCounter(df, col, rowsel=None):
	tots = col[:-1]
    df = pd.read_csv("bank_marketing.csv", low_memory=False)
	colCounter = df.groupby(col, dropna=False).size().reset_index(name='colCounter')
	totCounter = df.groupby(tots, dropna=False).size().reset_index(name='totCounter')
	percs = pd.merge(colCounter, totCounter, left_on=tots, right_on=tots, how="left")
	percs['percent'] = percs.colCounter / percs.totCounter
	if (rowsel is not None):
		percs = percs.loc[eval("percs." + rowsel)]
	return percs
