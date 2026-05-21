# 1. Creación de la matriz del menú [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Plato Fuerte", 15.50],
    ["Papas Fritas", "Acompañamiento", 4.50],
    ["Tarta", "Postre", 6.00],
    ["Filete", "Plato Fuerte", 24.00],
    ["Limonada Natural", "Bebida", 3.50],
    ["Pasta", "Plato Fuerte", 11.00]
]

# Definición de variables de control (Lógica de Negocio)
categoria_objetivo = "Plato Fuerte"
umbral_precio = 12.00
descuento = 0.15

print("=== GESTIÓN DE PRECIOS - MENÚ DEL RESTAURANTE ===")
print(f"Promoción: 15% OFF en '{categoria_objetivo}' con precio mayor a ${umbral_precio:.2f}\n")

# Encabezados de la salida
print(f"{'Producto':<25} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final':<12}")
print("-" * 72)

# 2. Procesamiento de la matriz y aplicación de la lógica
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Validar condiciones para aplicar el descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base # Mantiene el precio base si no cumple
        
    # 3. Salida de resultados
    print(f"{nombre:<25} | {categoria:<15} | ${precio_base:<11.2f} | ${precio_final:<11.2f}")