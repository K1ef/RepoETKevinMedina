def copias_genero(listaL, listaP, x):
    cont = 0
    for vuelta in listaL:
        if (vuelta in listaP):
            if (listaL[vuelta][2] == x):
                cont += (listaP[vuelta][1])
                print(f"El Género: {x} tiene un total de {cont} Copias dispobles.")

def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("====================================")

def mostrar_opcion():
    try:
        opc = int(input("Ingrese su opción (1-6): "))
        if (opc <1 or opc > 6):
            print("Error: Ingrese un número entre 1 y 6.")
    except ValueError:
        print("Error: No se admiten carácteres, ingrese un número entre 1 y 6.")
    return opc

def busquedaRango(listaP, listaL, rangoMin, rangoMax):
    for vuelta in listaP:
        if (listaP[vuelta][0] >= rangoMin or listaP[vuelta][0] <= rangoMax and listaP[vuelta][1] != 0):
            print(f"Titulo: {listaL[vuelta][0]}\tCódigo: {vuelta}")
        else:
            print("No hay libros en ese rango de multa")

def actualizar_multa(listaP, codigo):
    if (codigo not in listaP ):
        print("El Código ingresado no existe en la lista")
    else:
        print("Código encontrado con éxito")
        varNuevaMulta = validarPrecioMulta()
        listaP[codigo]=[varNuevaMulta]

def agregar_libro(listaL, listaP):
    varCodigo = validarCodigo()
    varTitulo = validarTitulo()
    varAutor = validarAutor()
    varGenero = validarGenero()
    varAnio = validarAnio()
    varEditorial = validarEditorial()
    varEs_Novedad = input("Ingrese si es Novedad (S/N): ").strip().upper
    if (varEs_Novedad == "S"):
        varEs_Novedad = True
    else:
        varEs_Novedad = False
    varPrecio_Multa = validarPrecioMulta()
    varCopias_Disponibles = validarCopias_Disponibles()
    listaL[varCodigo]=[varTitulo, varAutor, varGenero, varAnio, varEditorial, varEs_Novedad]
    listaP[varCodigo]=[varPrecio_Multa, varCopias_Disponibles]

def validarTitulo():
    while True:
        varTitulo = input("Ingrese el Título: ").strip()
        validarTexto(varTitulo)
        return varTitulo
    
def validarAutor():
    while True:
        varAutor = input("Ingrese el Autor: ")
        validarTexto(varAutor)
        return varAutor
    
def validarGenero():
    while True:
        varGenero = input("Ingrese el Género: ")
        validarTexto(varGenero)
        return varGenero
    
def validarAnio():
    while True:
        try:
            varAnio = int(input("Ingrese el Año: "))
            if (varAnio < 0):
                print("El Año ingresado no puede ser menor que cero, ingrese un año correcto para continuar.")
                continue
            return varAnio
        except ValueError:
            print("Error: No se admiten carácteres, ingrese un año correcto para continuar.")

def validarEditorial():
    while True:
        varEditorial = input("Ingrese la Editorial: ")
        validarTexto(varEditorial)
        return varEditorial

def validarCodigo():
    while True:
        varCodigo = input("Ingrese un Código para el Libro (Ej. 'L001'): ").strip()
        validarTexto(varCodigo)
        return varCodigo

def validarPrecioMulta():
    while True:
        try:
            varPrecio_Multa = int(input("Ingrese el precio de la Multa: ")).strip()
            if (varPrecio_Multa < 0):
                print("El Precio de la Multa no puede ser menor que cero.")
                continue
            return varPrecio_Multa
        except ValueError:
            print("Error: No se admiten carácteres, ingrese un número mayor que cero.")
    
def validarCopias_Disponibles():
    while True:
        try:
            varCopias_Disponibles = int(input("Ingrese el número de Copias: "))
            if (varCopias_Disponibles < 0):
                print("Error: Ingrese un número de Copias igual o mayor que cero.")
                continue
            return varCopias_Disponibles
        except ValueError:
            print("Error: No se admiten carácteres, ingrese un número igual a 0 o Mayor.")

def eliminar_libro(listaL, listaP, codigo):
    if (codigo not in listaL):
        print("El código ingresado no existe en la lista.")
    else:
        print("Codigo encontrado con exito.")
        del (listaL[codigo])
        if (codigo not in listaP):
            print("El Código ingresado no cuenta con informacíon en la lista de Préstamos.")
        else:
            del (listaP[codigo])

def validarTexto(texto):
    return texto != ""

dicLibros = {'L001': ['Sombras del sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
             'L002': ['Python en ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
             'L003': ['Mar y Viento', 'C. Silva', 'poesia', 2017, 'Litoral', False],
             'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
             'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
             'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False]}

dicPrestamos = {'L001': [500, 4],
                'L002': [700, 0],
                'L003': [300, 10],
                'L004': [400, 2],
                'L005': [600, 1],
                'L006': [350, 6]}

while True:

    mostrarMenu()

    opc = mostrar_opcion()

    if (opc == 1):
        genero = input("Ingrese el género para buscar copias: ")
        copias_genero(dicLibros, dicPrestamos, genero)
    elif (opc == 2):
        multaMinima = int(input("Ingrese un rango de Multa mínimo: "))
        multaMaxima = int(input("Ingrese un rango de Multa máximo: "))
        busquedaRango(dicPrestamos, dicLibros, multaMinima, multaMinima)
    elif (opc == 3):
        codigo = input("Ingrese el Código del libro para Actualizar Multa: ")
        actualizar_multa(dicPrestamos, codigo)
    elif (opc == 4):
        agregar_libro(dicLibros, dicPrestamos)
    elif (opc == 5):
        codigo = validarCodigo()
        eliminar_libro(dicLibros, dicPrestamos, codigo)
    elif (opc == 6):
        print("Saliendo...")
        break