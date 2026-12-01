# ==============================================================
# Nombre del estudiante: Brayan Yesith Fino Sotelo
# codigo del estudiante: 
#  Curso: Fundamentos de Programación
# Actividad: Fase 5 - Evaluación Final POA (Problema 2)
# Descripción: Gestión de menú de restaurante y promociones.
# ==============================================================

def calcular_precio_final(categoria, precio_base,
                          categoria_objetivo, umbral_precio):

    """
    Calcula el precio final aplicando un 15% de descuento
    si el producto pertenece a la categoría indicada
    y su precio supera el umbral establecido.
    """

    porcentaje_descuento = 0.15

    # Validar las categorías
    if not isinstance(categoria, str) or not isinstance(categoria_objetivo, str):
        raise TypeError("Las categorías deben ser texto.")

    # Validar el precio
    if not isinstance(precio_base, (int, float)) or isinstance(precio_base, bool):
        raise TypeError("El precio debe ser numérico.")

    if not isinstance(umbral_precio, (int, float)) or isinstance(umbral_precio, bool):
        raise TypeError("El umbral debe ser numérico.")

    if precio_base < 0 or umbral_precio < 0:
        raise ValueError("Los precios no pueden ser negativos.")

    # Aplicar la promoción si cumple las dos condiciones
    if (categoria.strip().lower() == categoria_objetivo.strip().lower()
            and precio_base > umbral_precio):

        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return precio_final


def main():

    # Matriz de productos: nombre, categoría y precio base
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 38000],
        ["Ajiaco Santafereño", "Platos Fuertes", 28000],
        ["Empanadas Criollas (x4)", "Entradas", 12000],
        ["Churrasco Argentino", "Platos Fuertes", 45000],
        ["Limonada de Coco", "Bebidas", 11000],
        ["Postre de Natas", "Postres", 14000],
        ["Salmón a la Plancha", "Platos Fuertes", 42000]
    ]

    # Parámetros de la promoción
    categoria_promocion = "Platos Fuertes"
    umbral_minimo = 30000

    print("=" * 85)
    print("       SISTEMA DE PROMOCIONES DEL RESTAURANTE")
    print(f"Promoción: 15% de descuento en {categoria_promocion}")
    print(f"Productos con precio superior a ${umbral_minimo:,.0f}")
    print("=" * 85)

    print(f"{'PRODUCTO':<26} | {'CATEGORÍA':<16} | {'PRECIO BASE':>13} | {'PRECIO FINAL':>13}")
    print("-" * 85)

    # Recorrer la matriz y calcular los precios
    for producto in menu_restaurante:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamar a la función para calcular el precio
        precio_final = calcular_precio_final(
            categoria,
            precio_base,
            categoria_promocion,
            umbral_minimo
        )

        # Mostrar si el producto recibió descuento
        etiqueta = " (15% DTO)" if precio_final < precio_base else ""

        print(
            f"{nombre:<26} | {categoria:<16} | "
            f"${precio_base:>11,.0f} | "
            f"${precio_final:>11,.0f}{etiqueta}"
        )

    print("=" * 85)
    print("Proceso finalizado correctamente.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()