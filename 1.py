import pandas as pd

data = {
    'x1': [1, 2, 8, 4, 1, 6],
    'x2': [100, 2, 3, 1, 2, 7],
    'x3': [34, 'ausente', 'ausente', 'ausente', 27, 44],
    'x4': [102, 121, 343, 'ausente', 121, 125]
}

df = pd.DataFrame(data)

df['x3'] = df['x3'].replace('ausente', None).astype(float)
df['x4'] = df['x4'].replace('ausente', None).astype(float)

df_imputado = df.fillna(df.median())

print("Data con la Mediana:")
print(df_imputado)