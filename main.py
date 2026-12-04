# =================================
#       BLOQUE 2 - LOGICA 
# =================================

def mostrar_menu():
    print("\n" + "=" * 50)
    print("SISTEMA DE GESTIÓN DE TALENTO HUMANO")
    print("=" * 50)
    print("1. Ver resumen general")
    print("2. Consultar solicitud por ID")
    print("3. Ver procesos que reuqieren seguimiento")
    print("4. Salir")
    
# BUSCAR REGISTRO POR SU IDENTIFICADOR    
def consultar_por_id(registros):
    id_busqueda = input("\nIngrese el ID de la solicitud: ").strip().upper()
    
    encontrado = False
    
    for registro in registros:
        if registro["id_registro"].upper() == id_busqueda:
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
        if (registro["requiere_seguimiento"] == True and registro["estado"] != "Finalizado" and registro["estado"] != "Cancelado"):
            print(f"{registro["id_registro"]} | "
                  f"{registro["actividad"]} | "
                  f"{registro["estado"]} | "
                  f"{registro["prioridad"]}"
            )
            contador +=1
    
    if contador == 0:
        print("No existe procesos pendientes de seguimiento.")
        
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
            print("\nGracias por utilizar el sistema. Adios!")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")
        