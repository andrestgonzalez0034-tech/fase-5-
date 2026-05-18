# --- MATRIZ DE DATOS ---
# Formato: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    ["C001", 210, 12],
    ["C002", 45,  2 ],
    ["C003", 150, 5 ],
    ["C004", 300, 10],
    ["C005", 55,  8 ],
    ["C006", 90,  1 ],
    ["C007", 200, 9 ],
]

# --- MÓDULO / FUNCIÓN ---
def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión
    según su duración (en segundos) y cantidad de clics.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Número de eventos clic registrados.

    Retorna:
        str: "Alto", "Bajo" o "Medio"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# --- FUNCIÓN PRINCIPAL ---
def generar_informe():
    """
    Recorre la matriz de sesiones, calcula la clasificación
    de cada una e imprime el informe final.
    """
    print("=" * 45)
    print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 45)
    print(f"{'ID Cliente':<12} {'Duración (s)':<15} {'Clics':<8} {'Clasificación'}")
    print("-" * 45)

    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} {duracion:<15} {clics:<8} {nivel}")

    print("=" * 45)

# --- PUNTO DE ENTRADA ---
generar_informe()