
alumnos = []


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_nota(nota):
    return nota > 0


def validar_edad(edad):
    return edad > 0


def mostrar_menu():
    print("\n======= MENÚ PRINCIPAL =======")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estado")
    print("5. Mostrar estudiante")
    print("6. Salir")
    print("=================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opción entre 1 y 6.")
        except ValueError:
            print("Debe ingresar un número válido.")




def agregar_alumno(lista_alumnos):

    nombre = input("Ingrese nombre del alumno: ")

    if not validar_nombre(nombre):
        print("Error: nombre inválido.")
        return

    try:
        edad = float(input("Ingrese edad: "))
    except ValueError:
        print("Error: La edad debe ser numero entero mayor que cero .")
        return

    if not validar_edad(edad):
        print("Error: el precio debe ser mayor que cero.")
        return

    try:
        nota = int(input("Ingrese nota: "))
    except ValueError:
        print("Error: la nota debe ser un numero decimal entre 1.0 y 7.0.")
        return

    if not validar_nota(nota):
        print("Error: el nota no puede ser negativo.")
        return

    alumno = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "disponible": False
    }

    lista_alumnos.append(alumno)

    print("Alumno agregado correctamente.")


def buscar_alumnos(lista_alumnos, nombre_buscar):

    for posicion in range(len(lista_alumnos)):
        if lista_alumnos[posicion]["nombre"] == nombre_buscar:
            return posicion

    return -1


def eliminar_alumno(lista_alumnos):

    nombre = input("Ingrese el nombre del alumno a eliminar: ")

    posicion = buscar_alumnos(lista_alumnos, nombre)

    if posicion != -1:
        lista_alumnos.pop(posicion)
        print("Alumno eliminado correctamente.")
    else:
        print(f"El alumno '{nombre}' no se encuentra registrado.")


def actualizar_estado(lista_alumnos):

    for alumno in lista_alumnos:

        if alumno["nota"] > 4.0:
            alumno["aprobado"] = True
        else:
            alumno["reprobado"] = False

    print("Disponibilidad actualizada correctamente.")


def mostrar_alumnos(lista_alumnos):

    actualizar_estado(lista_alumnos)

    if len(lista_alumnos) == 0:
        print("No existen alumnos registrados.")
        return

    print("\n=== LISTA DE ALUMNOS ===")

    for alumno in lista_alumnos:

        estado = "APROBADO"

        if not alumno["disponible"]:
            estado = "NO APROBADO"

        print(f"\nNombre: {alumno['nombre']}")
        print(f"Precio: ${alumno['precio']}")
        print(f"Stock: {alumno['stock']}")
        print(f"Estado: {estado}")
        print("*" * 40)



while True:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_alumno(alumnos)

    elif opcion == 2:

        nombre = input("Ingrese nombre del alumno a buscar: ")

        posicion = buscar_alumnos(alumnos, nombre)

        if posicion != -1:

            producto = alumnos[posicion]

            print("\nAlumno encontrado")
            print(f"Posición: {posicion}")
            print(f"Nombre: {alumnos['nombre']}")
            print(f"Edad: ${alumnos['edad']}")
            print(f"Nota: {alumnos['nota']}")

        else:
            print("Alumno no encontrado.")

    elif opcion == 3:
        eliminar_alumno(alumnos)

    elif opcion == 4:
        actualizar_estado(alumnos)

    elif opcion == 5:
        mostrar_alumnos(alumnos)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva pronto.")
        break