import pandas as pd
import os
import sys

def fileSummary(df, nrows=5, uniqueids=None):
	file = {}
	file['head'] = df.head(nrows)
	file['dtypes'] = df.dtypes
	file['nrows'] = df.shape[0]
	file['ncols'] = df.shape[1]
	file['index'] = df.index
	if (uniqueids is not None):
		file['uniqueids'] = df[uniqueids].nunique()
	return file


def displaydict(dicttodisplay):
	print(*(': '.join(map(str, x)) \
	for x in dicttodisplay.items()), sep='\n\n')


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

df = pd.read_csv("bank_marketing.csv", low_memory=False)
df.sedef gettots(df):
file = {}
file['min'] = df.min()
file['per15'] = df.quantile(0.15)
file['qr1'] = df.quantile(0.25)
file['med'] = df.median()
file['qr3'] = df.quantile(0.75)
file['per85'] = df.quantile(0.85)t_index('client_id', inplace=True)
#sys.path.append(os.getcwd() + "/helperfunctions")

dfinfo = fileSummary(df)
displaydict(dfinfo)

