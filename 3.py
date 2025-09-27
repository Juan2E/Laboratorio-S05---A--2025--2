import pandas as pd
from sklearn.impute import KNNImputer

file_path = "C:/Users/juan/Desktop/lab05/housing-with-missing-1.csv"
df = pd.read_csv(file_path, sep=";")


numeric_cols = df.select_dtypes('number').columns
df[numeric_cols] = KNNImputer(n_neighbors=5).fit_transform(df[numeric_cols])

print("\nPrimeras 5 filas del Data:")
print(df.head())
