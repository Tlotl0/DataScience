


def makefreqs(df, outfile):
	freqout = open(outfile, 'w')
	for col in df.select_dtypes(include=["category"]):
		print(col, "----------------------", "frequencies", df[col].value_counts().sort_index(), "percentages",
			df[col].value_counts(normalize=True).sort_index(), sep="\n\n", end="\n\n\n", file=freqout)
	freqout.close()
