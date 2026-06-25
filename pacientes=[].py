pacientes=[]

#caracteristicas paciente
def validar_nombre(nombre):
    return nombre.strip() !=""


def validar_edad(edad):
    return edad>0


def validar_temperatura(temperatura):
    return temperatura>=35 and temperatura<=42

#menu
def menu():
    print("====MENU====")
    print("1.agregar paciente")
    print("2.buscar paciente")
    print("3.eliminar paciente")
    print("4.actualizar estado")
    print("5.mostrar paciente")
    print("6.salir")

#opciones del menu
def leer_opcion():

    while True:
        try:
            opcion=int(input("ingresar una opcion (1-6)"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("debes ingresar un numero del 1 al 6")
        except ValueError:
            print("debes ingresar un numero entero valido")

#agregar nombre,edad y temperatura al paciente
def agregar_paciente():
    print=input("ingrese nombre del paciente")
    if not validar_nombre(nombre):
        print("el nombre no puede estar vacio")
        return
    
    try:
        edad=int(input("ingresar edad del paciente"))
        if not validar_edad(edad):
            print("debe ingresar una edad mayor a 0 ")
            return
    except ValueError:
        print("debe ser un numero entero valido")
        
    try:
        temperatura=int(input("ingrese la temperatura del paciente"))
        if not validar_temperatura(temperatura):
            print("la temperatura debe estar entre 35 y 45")
            return
    except ValueError:
        print("debe ingresar un numero valido")
        return
    
#mostrar estado del paciente
pacientes={
    "nombre":nombre ,
    "edad":edad,
    "temperatura":temperatura,
    "atendido":False
}

pacientes.append (pacientes)
print("paciente agregado")

#verificar que el paciente este agregado
def buscar_paciente(lista,nombre):
    for i in pacientes ["nombre"]==nombre:
        return i
    return -1

#actualizar estado del paciente (atendido o no)
def actualizar_estado(lista):
    for paciente in lista:
        if paciente["temperatura"]<=37:
            paciente["atendido"]
        else:
            paciente["atendido"]= False

#mostrar estado del paciente
def mostrar_pacientes(lsita):
    if len(pacientes)==0:
        print("no existen pacientes registrados")
        return

print("====LISTA DE PACIENTES====")
for paciente in pacientes:
    print(f"nombre:{paciente['nombre']}")
    print(f"edad:{paciente['edad']}")
    print(f"temperatura:{paciente['temperatura']}")

    if paciente["atendido"]:
        print("estado: atendido")
    else:
        print("estado: requiere atencion")

#programa del menu

while True:
    menu()
    opcion=leer_opcion()
    if opcion==1:
        agregar_paciente(pacientes)
    elif opcion==2:
        nombre=input("ingrese nombre del paciente que desea buscar")
        posicion=buscar_paciente(pacientes,nombre)
        if posicion !=1:
            print("paciente encontrado")
            print("posicion",posicion)
            print(pacientes[posicion])
        else:
            print("paciente no encontrado")
    elif opcion==3:
        nombre=input("ingrese paciente para eliminar:" )
        posicion=buscar_paciente(pacientes, nombre)
        if posicion !=-1:
            pacientes.pop(posicion)
            print("paciente eliminado")
        else:
            print(f"el paciente'{nombre}' no se encuentra registrado")
    elif opcion==4:
        actualizar_estado(pacientes)
        print("estado actualizados")
    elif opcion==5:
        mostrar_pacientes(pacientes)
    elif opcion==6:
        print("gracias por usar el sistema")
        break



