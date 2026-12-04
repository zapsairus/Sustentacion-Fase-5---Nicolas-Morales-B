#Definimos el menú
menu = [
    {"producto": "Alitas BBQ", "categoria": "Entrada", "precio_base": 12000},
    {"producto": "Ensalada Cesar", "categoria": "Entrada", "precio_base": 15000},
    {"producto": "Pasta Alfredo", "categoria": "Plato fuerte", "precio_base": 27000},
    {"producto": "Salmon Grillado", "categoria": "Plato fuerte", "precio_base": 38000},
    {"producto": "Cheesecake", "categoria": "Postre", "precio_base": 12000},
    {"producto": "Helado artesanal", "categoria": "Postre", "precio_base": 9000},
    {"producto": "Limonada natural", "categoria": "Bebida", "precio_base": 7000},
    {"producto": "Cafe", "categoria": "Bebida", "precio_base": 5000}
    ]

#importamos defaultdict
from collections import defaultdict

#agrupamos los producto por categoria
por_cat = defaultdict(list)
for p in menu:
    por_cat[p["categoria"]].append(p)

#se imprime el menu por categorias
for cat, producto in por_cat.items():
    print(f"\n=== {cat.upper()} ===")
    for p in producto:
        print(f"  • {p['producto']:<18} ${p['precio_base']:>8,}")

#se configura descunto, categoria y umbral 
descuento_categoria = "Bebida" 
descuento_porcentaje = 15
precio_minimo = 6000


#se avisa al usuario
print(f"\n🎉 ¡Tenemos descuentos del {descuento_porcentaje}% por hoy en la categoría: {descuento_categoria}! a productos con precios superiores a {precio_minimo}")


def normalizar(texto):
     return " ".join(texto.strip().lower().split())

#se pide el producto al usuario
def pedir_producto(menu):
    while True:
        opcion = normalizar(input("👉 Escribe el nombre del producto: "))

        if not opcion:
            print("❌ Debes escribir algo.\n")
            continue
    
        producto = next((p for p in menu if normalizar(p["producto"]) == opcion), None)

        if producto is None:
            print("❌ Opción inválida. Debes elegir un producto del menú.")
            continue

        return producto
 
#se calcula el precio final del producto
def mostrar_producto(producto, descuento_categoria, descuento_porcentaje, precio_minimo):
    precio = producto["precio_base"]

    if producto["categoria"] == descuento_categoria and precio > precio_minimo:
        total = precio * (1 - descuento_porcentaje / 100)
        tiene_descuento = True
    else:
        total = precio
        tiene_descuento = False

    return {
        "nombre": producto["producto"],
        "precio": precio,
        "tiene_descuento": tiene_descuento,
        "porcentaje": descuento_porcentaje if tiene_descuento else 0,
        "total": total,
    }

#se ejecuta el programa principal 
prod = pedir_producto(menu)

resultado = mostrar_producto(prod, descuento_categoria, descuento_porcentaje, precio_minimo)

#se muestra eñ resultado final
print("\n" + "-" * 50)
print(f"🛒 Producto:  {resultado['nombre']}")
print(f"💰 Precio:    ${resultado['precio']:,}")
if resultado["tiene_descuento"]:
        print(f"🏷️  Descuento:  -{resultado['porcentaje']}%")
else:
        print(f"🏷️  Descuento: No aplica")
print(f"✅ A pagar:   ${resultado['total']:,.0f}")
print("-" * 50)

