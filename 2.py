import pandas as pd
data = {
    'x1': [1, 2, 3, 4, 5, 6],
    'x2': [1, 2, 'ausente', 1, 'ausente', 7],
    'x3': [32, 30, 'ausente', 'ausente', 27, 44],
    'x4': [102, 'ausente', 343, 'ausente', 121, 'ausente']
}
df = pd.DataFrame(data)
for col in ['x2', 'x3', 'x4']:
    df[col] = df[col].replace('ausente', None).astype(float)
df_imputado = df.fillna(df.median())
print("Data con Mediana:")
print(df_imputado)
print("\nVerificación de Faltantes:")
print(df_imputado.isnull().sum())