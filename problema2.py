categoria_objetivo = "Platos fuertes"
umbral = 25000
descuento = 0.15

menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Sancocho de gallina", "Platos fuertes", 22000],
    ["Jugo natural de maracuyá", "Bebidas", 7000],
    ["Limonada de coco", "Bebidas", 28000],
    ["Torta de chocolate", "Postres", 12000],
    ["Empanadas x4", "Entradas", 10000],
    ["Salmón a la plancha", "Platos fuertes", 42000],
]


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral, descuento):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - descuento)
    return precio_base


print("=== REPORTE DE PRECIOS DEL MENÚ ===")
for producto in menu:
    precio_final = calcular_precio_final(producto[1], producto[2], categoria_objetivo, umbral, descuento)
    print("Producto:", producto[0], "| Precio base:", producto[2], "| Precio final:", precio_final)