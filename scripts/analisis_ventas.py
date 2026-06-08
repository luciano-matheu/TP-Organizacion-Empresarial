import pandas as pd

# Lectura del dataset
df = pd.read_csv("../datos/ventas.csv")

# Cálculo de ventas
df["total"] = df["cantidad"] * df["precio"]

ventas_totales = df["total"].sum()

producto_mas_vendido = (
    df.groupby("producto")["cantidad"]
    .sum()
    .idxmax()
)

print("Ventas totales:", ventas_totales)
print("Producto más vendido:", producto_mas_vendido)