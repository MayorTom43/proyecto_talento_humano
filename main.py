# =================================
#       BLOQUE 1 - DATOS
# =================================
import csv

ESTADOS_PERMITIDOS = (
    "Pendiente",
    "En proceso",
    "Finalizada",
    "Cancelada"
)
# CARGAR DATOS
def cargar_datos(nombre_archivo):
    registros = []
    categorias = set()
    
    with open(nombre_archivo, mode="r", encoding="utf-8-sig") as archivo:
        lector = csv.DictReader(archivo)
        
        for fila in lector:
            fila["dias_gestion"] = int(fila["dias_gestion"])
            fila["horas_dedicadas"] = float(fila["horas_dedicadas"])
            fila["requiere_seguimiento"] = (fila["requiere_seguimiento"].strip().title() in ["si", "sí"])
            fila["estado"] = (fila["estado"].strip())
            fila["categoria"] = (fila["categoria"].strip().title())
            
            categorias.add(fila["categoria"])
            
            registros.append(fila)
    return registros, categorias

# =================================
#       BLOQUE 2 - LOGICA 
# =================================

def mostrar_menu():
    print("\n" + "=" * 50)
    print("SISTEMA DE GESTIÓN DE TALENTO HUMANO")
    print("=" * 50)
    print("1. Ver resumen general")
    print("2. Consultar solicitud por ID")
    print("3. Ver procesos que requieren seguimiento")
    print("4. Ver gráfico")
    print("5. Salir")
    
# BUSCAR REGISTRO POR SU IDENTIFICADOR    
def consultar_por_id(registros):
    id_busqueda = input("\nIngrese el ID de la solicitud: ").strip().upper()
    
    encontrado = False
    
    for registro in registros:
        if registro["id_registro"] == id_busqueda:
            print("\nREGISTRO ENCONTRADO")
            print("-" * 40)
            
            print(f"ID: {registro["id_registro"]}")
            print(f"Actividad: {registro["actividad"]}")
            print(f"Área: {registro["area"]}")
            print(f"Categoría: {registro["categoria"]}")
            print(f"Prioridad: {registro["prioridad"]}")
            print(f"Estado: {registro["estado"]}")
            print(f"Días de gestión: {registro["dias_gestion"]}")
            print(f"horas dedicadas: {registro["horas_dedicadas"]}")
            print(f"Requiere seguimiento?: {registro["requiere_seguimiento"]}")
            
            encontrado = True
            break
    if not encontrado:
        print("\nNo existe ningun registro con ese ID.")
            
# MOSTRAR PROCESOS QUE REQUIEREN SEGUIMIENTO
def mostrar_seguimiento(registros):
    print("\nPROCESOS QUE REQUIEREN SEGUIMIENTO")
    print("-" * 40)
    
    contador = 0
    
    for registro in registros:
        if (registro["requiere_seguimiento"] == True and registro["estado"] != "Finalizada" and registro["estado"] != "Cancelada"):
            print(f"{registro["id_registro"]} | "
                  f"{registro["actividad"]} | "
                  f"{registro["estado"]} | "
                  f"{registro["prioridad"]}"
            )
            contador +=1
    
    if contador == 0:
        print("No existe procesos pendientes de seguimiento.")
 
# ==========================
#     BLOQUE 3 - ANALISIS
# ========================== 

from statistics import mean, median
import matplotlib.pyplot as plt

# RESUMEN GENRAL
def mostrar_resumen(registros):   
    total_registros = len(registros)
    
    conteo_estados = {
        "Pendiente": 0,
        "En proceso": 0,
        "Finalizada": 0,
        "Cancelada": 0
    }
    dias_gestion = []
    
    for registro in registros:
        estado = registro["estado"]
        
        if estado in conteo_estados:
            conteo_estados[estado] +=1

        dias_gestion.append(registro["dias_gestion"])
    
    promedio = mean(dias_gestion)
    mediana = median(dias_gestion)
    
    print("\n" + "=" * 50)
    print("RESUMEN GENERAL")
    print("=" * 50)
    
    print(f"\nTotal de registros: {total_registros}")
    
    print("\nESTADOS")
    
    for estado, cantidad in conteo_estados.items():
        porcentaje = (cantidad / total_registros) * 100
        
        print(
            f"{estado}: {cantidad} "
            f"({porcentaje:.1f}%)"
        )
    
    print("\nINDICADORES")
    
    print(f"Media dias gestión: {promedio:.2f}")
    print(f"Mediana dias gestión: {mediana}")
    
    categorias = set()
    
    for registro in registros:
        categorias.add(registro["categoria"])
        
    print("\nCATEGORIAS")
    
    for categoria in categorias:
        print("-", categoria)
        
    generar_conclusiones(
        conteo_estados,
        promedio,
        total_registros
    )
    
# GENERAL CONCLUSIONES
def generar_conclusiones(conteo_estados, promedio, total_registros):
    print("\nCONCLUSIONES")
    
    estado_mayor = max(
        conteo_estados,
        key=conteo_estados.get
    )
    
    print(
        f"1- El estado con mayor cantidad de registros es '{estado_mayor}'.")
    if promedio > 10:
        print("2- El promedio de dias de gestión estaalto y puede indicar retrasos en algunos procesos.")
    else:
        print("2- El promedio de gestión se encuentra dentro de un rango aceptable.")    
        
# GENERAR GRAFICOS
def grafico_estados(registros):
    conteo_estados = {
        "Pendiente": 0,
        "En proceso": 0,
        "Finalizada": 0,
        "Cancelada": 0
    }
    for registro in registros:
        estado = registro["estado"]
        if estado in conteo_estados:
            conteo_estados[estado] +=1
            
    estados = list(conteo_estados.keys())
    cantidades = list(conteo_estados.values())
    
    plt.figure(figsize = (8, 5))
    
    plt.bar(
        estados,
        cantidades,
        color = "steelblue"
    )
    
    plt.title("PROCESOS DE TALENTO HUMANO POR ESTADO")
    plt.xlabel("ESTADO")
    plt.ylabel("CANTIDAD")
    
    plt.show()
    
# MENU PRINCIPAL DEL PROGRAMA
def menu_principal(registros):
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            # FUNCION QUE DESARROLLA NAYIBE
            mostrar_resumen(registros)
        elif opcion == "2":
            consultar_por_id(registros)  
        elif opcion == "3":
            mostrar_seguimiento(registros) 
        elif opcion == "4":
            grafico_estados(registros) 
        elif opcion == "5":
            print("\nGracias por utilizar el sistema. Adios!")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")

registros, categorias = cargar_datos(r"C:\Users\lamah\OneDrive\Escritorio\ANALISIS Y VISUAL DATOS IA\proyecto final\talento_humano.csv")

menu_principal(registros) 