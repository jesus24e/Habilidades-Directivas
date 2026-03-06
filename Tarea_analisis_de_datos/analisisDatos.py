import pandas as pd

df = pd.read_csv("./datos_rendimiento_universidad.csv")


def materias_mayor_reprobacion(df):
    print("\nMATERIAS CON MAYOR ÍNDICE DE REPROBACIÓN\n")

    resultados = {}
    for materia in df["materia"].unique():
        registros = df[df["materia"] == materia]
        reprobados = len(registros[registros["calificacion"] < 6])
        resultados[materia] = reprobados / len(registros)

    for materia, indice in sorted(resultados.items(), key=lambda x: x[1], reverse=True):
        print(f"{materia:<20} → {indice*100:.2f}% de reprobación")


def carreras_mayor_promedio(df):
    print("\nPROMEDIO POR CARRERA\n")

    promedios = {}
    for carrera in df["carrera"].unique():
        califs = df[df["carrera"] == carrera]["calificacion"]
        promedios[carrera] = califs.mean()

    for carrera, promedio in sorted(promedios.items(), key=lambda x: x[1], reverse=True):
        print(f"{carrera:<30} → {promedio:.2f}")


def moda_por_semestre(df):
    print("\nMODA DE CALIFICACIONES POR SEMESTRE\n")

    for semestre in sorted(df["semestre"].unique()):
        califs = df[df["semestre"] == semestre]["calificacion"]
        conteo = califs.value_counts()
        moda = conteo.index[0]
        print(f"Semestre {int(semestre)} → Moda: {moda:.2f}")


def carrera_alto_bajo(df):
    print("\nCARRERA CON MEJOR Y PEOR PROMEDIO\n")

    promedios = {}
    for carrera in df["carrera"].unique():
        califs = df[df["carrera"] == carrera]["calificacion"]
        promedios[carrera] = califs.mean()

    mejor = max(promedios, key=promedios.get)
    peor = min(promedios, key=promedios.get)

    print(f"Mayor promedio  → {mejor} ({promedios[mejor]:.2f})")
    print(f"Menor promedio  → {peor} ({promedios[peor]:.2f})")


def semestres_por_carrera(df):
    print("\nSEMESTRES MÁS Y MENOS CRÍTICOS POR CARRERA\n")

    for carrera in df["carrera"].unique():
        datos_carrera = df[df["carrera"] == carrera]

        promedios = {}
        for (año, semestre), grupo in datos_carrera.groupby(["año", "semestre"]):
            promedios[(año, semestre)] = grupo["calificacion"].mean()

        mejor = max(promedios, key=promedios.get)
        peor = min(promedios, key=promedios.get)

        print(f"\n{carrera}")
        print(f"   Mejor periodo → Año {int(mejor[0])}, Semestre {int(mejor[1])} ({promedios[mejor]:.2f})")
        print(f"   Peor periodo  → Año {int(peor[0])}, Semestre {int(peor[1])} ({promedios[peor]:.2f})")


def riesgos_academicos(df):
    print("\nANÁLISIS DE RIESGOS ACADÉMICOS\n")

    # Materias críticas
    print("Materias con alto índice de reprobación (>40%)")
    for materia in df["materia"].unique():
        registros = df[df["materia"] == materia]
        reprobados = len(registros[registros["calificacion"] < 7])
        indice = reprobados / len(registros)
        if indice > 0.4:
            print(f"   {materia} → {indice*100:.2f}%")

    # Carreras bajo promedio
    print("\nCarreras con bajo promedio general (<7.5)")
    for carrera in df["carrera"].unique():
        promedio = df[df["carrera"] == carrera]["calificacion"].mean()
        if promedio < 7.5:
            print(f"   {carrera} → {promedio:.2f}")

    # Semestre más crítico
    print("\nSemestre más crítico a nivel general")
    peor_promedio = float("inf")
    peor_periodo = None
    for (año, semestre), grupo in df.groupby(["año", "semestre"]):
        promedio = grupo["calificacion"].mean()
        if promedio < peor_promedio:
            peor_promedio = promedio
            peor_periodo = (año, semestre)

    print(f"   Año {int(peor_periodo[0])}, Semestre {int(peor_periodo[1])} ({peor_promedio:.2f})")

    # Tendencia por carrera
    print("\nTendencia por carrera")
    for carrera in df["carrera"].unique():
        datos = df[df["carrera"] == carrera]
        promedios_anuales = []
        for año in sorted(datos["año"].unique()):
            promedio = datos[datos["año"] == año]["calificacion"].mean()
            promedios_anuales.append(promedio)

        if len(promedios_anuales) < 2:
            estado = "Datos insuficientes"
        elif all(promedios_anuales[i] >= promedios_anuales[i+1] for i in range(len(promedios_anuales)-1)):
            estado = "Tendencia negativa continua"
        elif promedios_anuales[-1] < sum(promedios_anuales) / len(promedios_anuales):
            estado = "Posible tendencia negativa"
        else:
            estado = "Estable/Positiva"

        print(f"   {carrera:<30} → {estado}")


def menu():
    opciones = {
        "1": ("Materias con mayor índice de reprobación", materias_mayor_reprobacion),
        "2": ("Carreras con mayor promedio", carreras_mayor_promedio),
        "3": ("Moda por semestre", moda_por_semestre),
        "4": ("Carrera alto y bajo promedio", carrera_alto_bajo),
        "5": ("Semestres críticos por carrera", semestres_por_carrera),
        "6": ("Riesgos académicos", riesgos_academicos),
    }

    while True:
        print("\n========= MENÚ =========")
        for key, (nombre, _) in opciones.items():
            print(f"{key}. {nombre}")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "7":
            break
        elif opcion in opciones:
            opciones[opcion][1](df)
        else:
            print("Opción inválida")


menu()