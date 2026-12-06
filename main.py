# Main Expense Tracker.
import random
from datetime import date
from random import choice

import questionary
from questionary import Style, Choice
import string

estilo_menu = Style([("selected", "noreverse"), ("highlighted", "reverse")])

# Listas y variables
hoy = date.today().strftime("%d/%m/%y")
gastos = {"AB2": ['06/12/26', 17400, 'Mercado', 'Carne']}
categorias = ["Sin Especificar", "Mercado", "Salud", "Deporte", "Entretenimiento",
              "Otros"]  # Que "Sin especificar" sea default depende de que este primero en la lista.
contador_id = 0  # Contador autoincrement para el ID
menu = ["1. Ver Gastos.", "2. Registrar Gasto.", "3. Borrar Gasto.", "4. Salir."]


# Functions
# Funcion Seleccion de categorias con questionary
def menu_categorias(lista_categorias):
    cat_elegida = questionary.select(
        "Seleccione una categoria para continuar",
        choices=lista_categorias,
        qmark="",
        instruction="(Utilizá las flechas)",
        erase_when_done=True,
        style=estilo_menu,
    ).ask()
    print(f"Categoria seleccionada: {cat_elegida}")
    return cat_elegida


# Funcion de registro de gastos
def registro_gastos(monto, categoria, detalle, contador):  # Funcion para registrar un gasto en el diccionario
    if monto > 0:
        contador += 1
        id = string.ascii_uppercase[categorias.index(categoria)] + random.choice(string.ascii_uppercase) + str(
            contador)
        fecha = date.today().strftime("%d/%m/%y")
        gastos[id] = [fecha, monto, categoria, detalle]
    return contador


# Funcion de ver gastos
def ver_gastos(lista_gastos):  # Funcion de ver gastos
    print("-" * 21, "Tabla de Gastos", "-" * 21)
    print(f"{'ID':<6}{'Fecha':<12}{'Gasto':>10}   {'Categoria':<18}{'Detalle':<20}")
    total_gasto = 0
    for gasto in lista_gastos:
        print(
            f"{gasto:<6}{lista_gastos[gasto][0]:<12}{lista_gastos[gasto][1]:>10,}   {lista_gastos[gasto][2]:<18}{lista_gastos[gasto][3]:<20}")
        total_gasto += lista_gastos[gasto][1]
    print("-" * 60)
    print(f"{"Total Gastado: $":<0}{total_gasto:>7,}")

def borrar_gastos(gastos):
    opcion_borrar = questionary.select("Seleccione una opcion",
                                       choices=gastos,
                                       qmark="",).ask()


while True:
    eleccion_menu = questionary.select("Seleccione una opción par continuar",
                                       choices=menu,
                                       qmark="",
                                       instruction="(Utilizá las flechas)",
                                       erase_when_done=True,
                                       style=estilo_menu, ).ask()
    if eleccion_menu == "4. Salir.":
        break
    elif eleccion_menu == "1. Ver Gastos.":
        ver_gastos(gastos)
    elif eleccion_menu == "2. Registrar Gasto.":
        monto_de_gasto = int(questionary.text("Introduce el monto de la gasto: ",
                                                qmark="",
                                                erase_when_done=True,
                                                ).ask())
        print(f"Monto de la gasto: {monto_de_gasto:,.2f}")
        cat_elegida = menu_categorias(categorias)
        detalle_de_gasto = questionary.text("Introduce la detalle de la gasto:",
                                            qmark="",
                                            erase_when_done=True,
                                            ).ask()
        print(f"Detalle de la gasto: {detalle_de_gasto}")
        contador_id = registro_gastos(monto_de_gasto, cat_elegida, detalle_de_gasto, contador_id)
    elif eleccion_menu == "3. Borrar Gasto.":
        if gastos == {}:
            print("No hay gastos")
            continue
        lista_borrar = []
        for id_gasto in gastos:
            registro_gasto = (f"{id_gasto:<6} {gastos[id_gasto][0]:<12}{gastos[id_gasto][1]:>10,}   {gastos[id_gasto][2]:<18}{gastos[id_gasto][3]:<20}")  #Almaceno en la variable "registro_gasto" la fila que el usuario va a ver en la lista.
            lista_borrar.append(Choice(title=registro_gasto, value=id_gasto))
        lista_borrar.append(Choice(title="Regresar al menu principal", value=False))
        id_elegido = questionary.select(
            "-" * 21 + " Tabla de Gastos " + "-" * 21 + "\n"
            + f"{'ID':<6}{'Fecha':<12}{'Gasto':>10}   {'Categoria':<18}{'Detalle':<20}\n"
            + "Seleccione el gasto a borrar",
            choices=lista_borrar, qmark="", instruction="(Utilizá las flechas)", erase_when_done=True, style=estilo_menu).ask()
        if id_elegido == False:
            continue
        eliminar_transaccion = questionary.confirm("Estas seguro que desea elminar",qmark="",instruction="(Utiliza Y para si y N para no)",style=estilo_menu,default=False,).ask()
        if eliminar_transaccion:
            del gastos[id_elegido]
            print(f"El gasto con ID: {id_elegido} fue eliminado")




