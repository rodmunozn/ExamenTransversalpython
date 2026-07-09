# Diccionario 1
planes = {
    "f001": ["Plan Básico", "mensual", 1, False, False, "libre"],
    "f002": ["Plan Full", "mensual", 1, True, True, "libre"],
    "f003": ["Plan Estudiante", "trimestral", 3, False, True, "tarde"],
    "f004": ["Plan Senior", "trimestral", 3, True, False, "mañana"],
    "f005": ["Plan Anual Pro", "anual", 12, True, True, "libre"],
    "f006": ["Plan Nocturno", "mensual", 1, False, True, "noche"],
}
# Diccionario 2
incripcion = {
    "f001": [14990, 30],
    "f002": [22990, 10],
    "f003": [39990, 0],
    "f004": [35990, 6],
    "f005": [159990, 2],
    "f006": [18990, 15],
}

#Funcion opciones del menu a mostrar 
def opciones_delmenú():
    print ("=== Menú Principal ===");
    print ("=====================");
    print ("1. Cupos por tipo de plan ");
    print ("2. Búsqueda de planes por rango de precio ");
    print ("3. Actualizar precio ");
    print ("4. Agregar plan");
    print ("5. Eliminar plan ");
    print ("6. Salir");
    print ("=====================")

# Funcion para validar que la opcion del menu sea entre 1 y 6
def leer_opcion():
    while True:
        try:
            opc = int (input("Ingrese una opcion del menú"));
            if 1<= opc <=6:
                return opc;
            else:
                print ("Ingrese un valor numerico entre 1 y 6");
        except ValueError:
            print ("Error! Debe ser un numero entero positivo");


# funcion para que el nombre no este vacio ni tenga espacios en blancos
def validar_nombredelplan (plan):
    return (plan.strip()!="");

# funcion con tipos de planes existentes
def validar_tipoplan(tipo):
    return tipo == ("mensual" or "trimestral" or "anual").lower;

#Validamos que el horario no este vacio y tampoco tenga espacios en blancos 
def validar_horario(horario):
    return (horario.strip()!="");



# Funcion vereficar cupos disponibles 
def actualizar_cuposdisponibles (cupos):
    for i in range (len(planes)):
        if (cupos [i]["cupos"] >= 1):
            cupos [i]["cupos disponibles"]== True;


# Funcion para verificar nombre del plan 
def nombre_plan(plan):
    plan == input (f"Ingrese nombre del plan que desea {planes}");

# Funcion para verefica que el tipo a ingresar corresponda a los existentes
def cupos_tipo(tipo):
    tipo == str (input("Ingrese tipo de plan que desea "))
    if not validar_tipoplan(tipo):
        print ("el tipo de plan no cumple los requisitos ");
        return;


# Funcion para verficar el valor del plan 
def buscar_planvalor(valor):
    while True:
        try: 
            valor = int (input("Ingrese el rango devalor del plan que desea ver "));
        except ValueError:
            print ("Debe ingresar valores enteros ");

            if not valor >= {incripcion} :
                print ("No exite plan con ese valor ");
            else:
                return valor ;


# Opcionoes del menu 
while True:
    opciones_delmenú();
    opc = leer_opcion;

    if opc == 1:
        actualizar_cuposdisponibles
        print (f"Cupos disponibles {actualizar_cuposdisponibles} ");

    elif opc == 2:
        pass
    elif opc == 3:
        pass
    elif opc == 4:
        pass
    elif opc == 5:
        pass

    elif opc ==6:
        print ("Programa finzalido");
        break;
    else:
        print ("Debe seleccionar una opcion válida")
