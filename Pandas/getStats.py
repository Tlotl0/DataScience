import pandas as pd

#function to create a statistical panda dataframe
def getStats(df):
	stat = {}
	stat['min'] = df.min()
	stat['per15'] = df.quantile(0.15)
	stat['qr1'] = df.quantile(0.25)
	stat['med'] = df.median()
	stat['qr3'] = df.quantile(0.75)
	stat['per85'] = df.quantile(0.85)
	stat['max'] = df.max()
	stat['count'] = df.count()
	stat['mean'] = df.mean()
	stat['iqr'] = stat['qr3'] - stat['qr1']
	return pd.DataFrame(stat)