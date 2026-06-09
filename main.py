# GREEN-TRUST ANALYTICS
# Global Solution / Matemática Aplicada

import matplotlib.pyplot as plt


# Simulação de dados obtidos por satélite Sentinel-2 ao longo de um ano 
meses = [
    "Jan", "Fev", "Mar", "Abr",
    "Mai", "Jun", "Jul", "Ago",
    "Set", "Out", "Nov", "Dez"
]

# Valores simulados de NDVI
# (Índice de Vegetação por Diferença Normalizada)
ndvi = [
    0.52, 0.56, 0.59, 0.63,
    0.67, 0.71, 0.74, 0.76,
    0.78, 0.80, 0.81, 0.82
]


# Função utilizada:
# B = 50 + 200 * NDVI
# B = Biomassa estimada (tCO₂e)
# NDVI = Índice de vegetação obtido por satélite
# Quanto maior o NDVI, maior a biomassa estimada.


def calcular_biomassa(valor_ndvi):
    return 50 + (200 * valor_ndvi)



biomassa = []

for valor in ndvi:
    biomassa.append(calcular_biomassa(valor))


# EXIBIÇÃO DOS RESULTADOS

print("\n====================================")
print(" GREEN-TRUST ANALYTICS")
print(" RESULTADOS DA SIMULAÇÃO")
print("====================================\n")

for mes, indice, bio in zip( meses, ndvi, biomassa):
    print(f"{mes:>3} | NDVI = {indice:.2f} | Biomassa = {bio:.1f} tCO₂e")


# GRÁFICO DO NDVI

plt.figure(figsize=(10, 6))

plt.plot(meses, ndvi, marker="o", linewidth=3)

plt.title("Evolução do NDVI Obtido pelo Satélite Sentinel-2", fontweight="bold")

plt.xlabel("Meses")

plt.ylabel("Índice NDVI")

plt.grid(True)

plt.tight_layout()

plt.show()


# GRÁFICO DA BIOMASSA

plt.figure(figsize=(10, 6))

plt.bar(meses, biomassa)

plt.title("Biomassa Estimada a partir do NDVI", fontweight="bold")

plt.xlabel("Meses")

plt.ylabel("Biomassa (tCO₂e)")

plt.grid(True)

plt.tight_layout()

plt.show()


# ESTATÍSTICAS GERAIS

ndvi_medio = sum(ndvi) / len(ndvi)

biomassa_media = ( sum(biomassa) / len(biomassa))

print("\n====================================")
print(" RESUMO ESTATÍSTICO")
print("====================================")

print(f"\nNDVI Médio: {ndvi_medio:.2f}")

print(f"Biomassa Média: {biomassa_media:.1f} tCO₂e")

print(f"Biomassa Inicial: {biomassa[0]:.1f} tCO₂e")

print(f"Biomassa Final: {biomassa[-1]:.1f} tCO₂e")

crescimento = ( ((biomassa[-1] - biomassa[0]) / biomassa[0]) * 100)

print(f"Crescimento Total: {crescimento:.2f}%")

print("\n====================================")
print(" FIM DA SIMULAÇÃO")
print("====================================")