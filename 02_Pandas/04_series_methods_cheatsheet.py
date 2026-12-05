import pandas as pd

s = pd.Series([10, 20, 30])

s.loc[0]          # Label-based access
s.iloc[1]         # Position-based access
s.mean()          # Average
s.max()           # Maximum
s.min()           # Minimum
s.sum()           # Sum
s.isnull()        # Check missing values
s.dropna()        # Remove missing values
s.fillna(0)       # Fill missing values
s[s > 15]         # Filter values