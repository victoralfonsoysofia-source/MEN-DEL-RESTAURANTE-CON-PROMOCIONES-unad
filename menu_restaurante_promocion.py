# MENÚ DEL RESTAURANTE CON PROMOCIONES
# ==========================================

# Matriz del menú
# [Nombre del producto, Categoría, Precio base]

menu = [
    ["Hamburguesa Doble", "Comida Rápida", 28000],
    ["Pizza Personal", "Comida Rápida", 32000],
    ["Jugo Natural", "Bebida", 12000],
    ["Pechuga Grill", "Plato Fuerte", 40000],
    ["Arroz Mixto", "Plato Fuerte", 30000],
    ["Ensalada Verde", "Saludable", 18000]
]

# Categoría con promoción
categoria_promocion = "Plato Fuerte"

# Precio mínimo para aplicar descuento
precio_minimo = 25000

# ==========================================
# FUNCIÓN PARA CALCULAR EL PRECIO FINAL
# ==========================================

def calcular_precio_final(nombre, categoria, precio_base):

    # Verificar condiciones para descuento
    if categoria == categoria_promocion and precio_base > precio_minimo:

        descuento = precio_base * 0.15
        precio_final = precio_base - descuento

        print("\nEl producto", nombre, "recibió un descuento del 15%")

    else:

        precio_final = precio_base

        print("\nEl producto", nombre, "no tiene descuento")

    return precio_final

# ==========================================
# MOSTRAR MENÚ
# ==========================================

print("=========== MENÚ ===========\n")

for i in range(len(menu)):

    print(i + 1, "-", menu[i][0], "- $", menu[i][2])

# ==========================================
# ESCOGER PRODUCTO
# ==========================================

opcion = int(input("\nSeleccione el número del producto: "))

# Obtener datos del producto seleccionado
producto = menu[opcion - 1]

nombre = producto[0]
categoria = producto[1]
precio_base = producto[2]

# Llamar función
precio_final = calcular_precio_final(nombre, categoria, precio_base)

# ==========================================
# RESULTADO FINAL
# ==========================================

print("\n======= FACTURA =======")
print("Producto:", nombre)
print("Categoría:", categoria)
print("Precio base: $", precio_base)
print("Precio final: $", round(precio_final))
print("=======================")
