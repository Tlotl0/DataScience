
#function to find missing statistical panda dataframe values
def getMissingStats(df, byrowperc=False):
    return df.isnull().sum(), df.isnull().sum(axis=1).value_counts(normalize=byrowperc).sort_index()

