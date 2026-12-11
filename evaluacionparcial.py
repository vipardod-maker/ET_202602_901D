equipos={
    'ME001':['Ecografo Digital','imagenologia','Siemens','avanzado',True,'medTech'],
    'ME002':['Monitor ECG','cardiologia','Philips','intermedio',False,'CardioSup'],
    'ME003':['Ventilador UCI','neumologia','Drager','avanzado',True,'Clinicpro'],
    'ME004':['Tensiometro digital','medcina_general','Omron','basico',False,'medbasic'],
    'ME005':['Lampara Quirurgica','cirugia','Trumpf','avanzado',True,'SurgEquip'],
    'ME006':['Oximetro portatil','Medicina_general','Masimo','basico',False,'medBasic'],
}
mantenimiento={
    'ME001':[250000, 3],
    'ME002':[120000, 0],
    'ME003':[380000, 2],
    'ME004':[45000, 8],
    'ME005':[290000, 1],
    'ME006':[35000, 10],
}

def mostrar_menu():
    print("===============MENÚ PRINCIPAL===============")
    print("1.-Unidades por área")
    print("2.-Búsqueda de equipos por rango de precio")
    print("3.-Actualizar precio de equipo")
    print("4.-Agregar equipo")
    print("5.-Eliminar equipo")
    print("6.-Salir")
    print("============================================")


while True:
    try:
        opcion=int(input("Ingrese una opción:"))
    except ValueError:
        print("Error, debe ser un numero entre 1 y 6.")
        break    

def validar_nombre(nombre):
    if nombre != "":
        return True
    
def validar_area(area):
    if area != "":
        return True

def validar_marca(marca):
    if marca != "":
        return True
    
def validar_clasificacion(clasificacion):
    if clasificacion == "basico" or clasificacion == "intermedio" or clasificacion == "avanzado":
        return True
    else:
        return False

def validar_calibracion(calibracion):
    if calibracion == "s":
        return True
    else:
        if calibracion == "o":
            return False




def mostrar_menu():
    while True:
        try:
            if opcion == 1:
                print("Unidades por área.")
            elif opcion == 2:
                print("equipo por rango de precio.")
            elif opcion == 3:
                print("Actualizacion realizada con exito.")
            elif opcion == 4:
                print("Equipo agregado.")
            elif opcion == 5:
                print("Equipo eliminado.")
            else:
                break
        except ValueError:
            print("Error debe ser un numero entre 1 y 6.")
    print("Programa finalizado.") 
    print("gracias por usar el sistema")  
    