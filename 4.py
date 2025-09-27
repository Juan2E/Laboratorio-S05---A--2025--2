import pandas as pd
from sklearn.experimental import enable_iterative_imputer  
from sklearn.impute import IterativeImputer

file_path = "C:/Users/juan/Desktop/lab05/housing-with-missing-1.csv"
df = pd.read_csv(file_path, sep=";")

rows_with_nan = df[df.isnull().any(axis=1)]


numeric_cols = df.select_dtypes('number').columns
df[numeric_cols] = IterativeImputer(random_state=42).fit_transform(df[numeric_cols])

print("\nFilas completas:")
print(df.loc[rows_with_nan.index])
