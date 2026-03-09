import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/ventas.csv")
df["ventas_totales"] = df["precio"] * df["cantidad"]

print("Primeras filas:")
print(df.head())
print("\nInformación del dataset:")
print(df.info())
print("\nEstadísticas:")
print(df.describe())


ventas_producto = df.groupby("producto")["ventas_totales"].sum()
plt.figure()
ventas_producto.plot(kind="bar")
plt.title("Ventas Totales por Producto")
plt.xlabel("Producto")
plt.ylabel("Ventas")
plt.show()


ventas_ciudad = df.groupby("ciudad")["ventas_totales"].sum()
plt.figure()
sns.barplot(x=ventas_ciudad.index, y=ventas_ciudad.values)
plt.title("Ventas Totales por Ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Ventas")
plt.show()