# Main Expense Tracker.
import random
from datetime import date
from operator import add

import questionary
from questionary import Style, Choice
import string
import os
import time

estilo_menu = Style([("selected", "noreverse"), ("highlighted", "reverse")])

# Listas y variables
hoy = date.today().strftime("%d/%m/%y")
gastos = {"AB2": ['06/12/26', 17400, 'Mercado', 'Carne'],
          # Gastos de prueba (borrar antes de la versión final)
          "BK101": ['01/12/26', 8500, 'Mercado', 'Verdulería'],
          "BT102": ['03/12/26', 12300, 'Mercado', 'Supermercado'],
          "CM103": ['02/12/26', 6200, 'Salud', 'Farmacia'],
          "CR104": ['04/12/26', 15000, 'Salud', 'Consulta médica'],
          "DF105": ['01/12/26', 25000, 'Deporte', 'Cuota gimnasio'],
          "DW106": ['05/12/26', 4800, 'Deporte', 'Botella y toalla'],
          "EP107": ['03/12/26', 9000, 'Entretenimiento', 'Cine'],
          "ES108": ['05/12/26', 6500, 'Entretenimiento', 'Streaming'],
          "FH109": ['02/12/26', 3200, 'Otros', 'Regalo'],
          "AZ110": ['04/12/26', 1500, 'Sin Especificar', 'Varios']}
categorias = ["Sin Especificar", "Mercado", "Salud", "Deporte", "Entretenimiento",
              "Otros"]  # Que "Sin especificar" sea default depende de que esté primero en la lista.
contador_id = 0  # Contador autoincrement para el ID
menu = ["1. Ver Gastos.", "2. Registrar Gasto.", "3. Borrar Gasto.", "4. Salir."]
menu_ver_gastos = ["1. Ver gastos.", "2. Ver gasto por categoria.", "3. Ver promedio de gastos","4. Volver al menu principal."]


# Functions
# Función general: da formato argentino a un monto ($ 17.400, sin decimales)
def formatear_monto(monto):
    return f"$ {round(monto):,}".replace(",", ".")


# Función general: da formato argentino a un porcentaje (34,9%, un decimal)
def formatear_porcentaje(porcentaje):
    return f"{porcentaje:.1f}%".replace(".", ",")


# 1. Ver gastos
# Función de ver gastos
def ver_gastos(lista_gastos):  # Función de ver gastos
    print("-" * 21, "Tabla de Gastos", "-" * 21)
    print(f"{'ID':<6}{'Fecha':<12}{'Gasto':>10}   {'Categoría':<18}{'Detalle':<20}")
    total_gasto = 0
    for gasto in lista_gastos:
        print(
            f"{gasto:<6}{lista_gastos[gasto][0]:<12}{formatear_monto(lista_gastos[gasto][1]):>10}   {lista_gastos[gasto][2]:<18}{lista_gastos[gasto][3]:<20}")
        total_gasto += lista_gastos[gasto][1]
    print("-" * 60)
    print(f"Total Gastado: {formatear_monto(total_gasto)}")

#Funcion ver gasto por categorias
def ver_gastos_categorias(lista_gastos):
    gastos_categorias = {}
    total_gastado = 0
    for gasto in lista_gastos:
        categoria = lista_gastos[gasto][2]
        monto = lista_gastos[gasto][1]
        total_gastado += monto
        if categoria in gastos_categorias:
            gastos_categorias[categoria] += monto
        else:
            gastos_categorias[categoria] = monto
    print("-" * 10, "Gastos por Categoría", "-" * 10)
    print(f"{'Categoría':<18}{'Monto':>12}{'Porcentaje':>12}")
    for max_cat in sorted(gastos_categorias, key=gastos_categorias.get, reverse=True):
        porcentaje_cat = gastos_categorias[max_cat] / total_gastado * 100
        bloques = round(porcentaje_cat / 2)  # Cada bloque representa 2%
        if bloques == 0:  # Toda categoría con gastos muestra al menos un bloque
            bloques = 1
        print(f"{max_cat:<18}{formatear_monto(gastos_categorias[max_cat]):>12}{formatear_porcentaje(porcentaje_cat):>12} {"█" * bloques}")
    print("-" * 42)
    print(f"{'Total':<18}{formatear_monto(total_gastado):>12}{formatear_porcentaje(100):>12}")

def promedio_gasto(lista_gastos): #Funcion para calcular el promedio de gastos.
    gastos_total = 0
    for gasto in lista_gastos:
        gastos_total += lista_gastos[gasto][1]
    prom_final = gastos_total / len(lista_gastos)
    print(f"El promedio total es {formatear_monto(prom_final)} de {len(lista_gastos)} gastos realizados ")




# 2. Registrar gasto
# Función de selección de categorías con questionary
def menu_categorias(lista_categorias):
    cat_elegida = questionary.select(
        "Seleccione una categoría para continuar",
        choices=lista_categorias,
        qmark="",
        instruction="(Utilizá las flechas)",
        erase_when_done=True,
        style=estilo_menu,
    ).ask()
    print(f"Categoría seleccionada: {cat_elegida}")
    return cat_elegida


# Función de registro de gastos
def registro_gastos(monto, categoria, detalle, contador):  # Función para registrar un gasto en el diccionario
    if monto > 0:
        contador += 1
        id = string.ascii_uppercase[categorias.index(categoria)] + random.choice(string.ascii_uppercase) + str(
            contador)
        fecha = date.today().strftime("%d/%m/%y")
        gastos[id] = [fecha, monto, categoria, detalle]
    return contador


# Función de la pantalla de registrar: pregunta los datos y llama a registro_gastos
def pantalla_registrar(contador):
    monto_de_gasto = int(questionary.text("Introduce el monto del gasto: ",
                                          qmark="",
                                          erase_when_done=True,
                                          ).ask())
    print(f"Monto del gasto: {formatear_monto(monto_de_gasto)}")
    cat_elegida = menu_categorias(categorias)
    detalle_de_gasto = questionary.text("Introduce el detalle del gasto:",
                                        qmark="",
                                        erase_when_done=True,
                                        ).ask()
    print(f"Detalle del gasto: {detalle_de_gasto}")
    agregar_gasto_ticket = questionary.confirm("¿Está seguro de que desea agregar este gasto?", qmark="",
                                               instruction="(Utiliza Y para SÍ y N para NO)", style=estilo_menu,
                                               default=False, ).ask()
    if agregar_gasto_ticket:
        contador = registro_gastos(monto_de_gasto, cat_elegida, detalle_de_gasto, contador)
        os.system("clear")
        print("Gasto registrado correctamente")
        time.sleep(2)
    return contador


# 3. Borrar gasto
# Función de borrar gastos
def borrar_gastos(gastos):
    if gastos == {}:
        print("No hay gastos")
        questionary.press_any_key_to_continue("Presione cualquier tecla para volver al menú principal").ask()
        return

    lista_borrar = []
    for id_gasto in gastos:
        registro_gasto = (
            f"{id_gasto:<6} {gastos[id_gasto][0]:<12}{formatear_monto(gastos[id_gasto][1]):>10}   {gastos[id_gasto][2]:<18}{gastos[id_gasto][3]:<20}")  # Almaceno en la variable "registro_gasto" la fila que el usuario va a ver en la lista.
        lista_borrar.append(Choice(title=registro_gasto, value=id_gasto))
    lista_borrar.append(Choice(title="Regresar al menú principal", value=False))
    id_elegido = questionary.select(
        "-" * 21 + " Tabla de Gastos " + "-" * 21 + "\n"
        + f"{'ID':<6}{'Fecha':<12}{'Gasto':>10}   {'Categoría':<18}{'Detalle':<20}\n"
        + "Seleccione el gasto a borrar",
        choices=lista_borrar, qmark="", instruction="(Utilizá las flechas)", erase_when_done=True,
        style=estilo_menu).ask()
    if id_elegido == False:
        return

    eliminar_transaccion = questionary.confirm("¿Está seguro de que desea eliminar este gasto?", qmark="",
                                               instruction="(Utiliza Y para sí y N para no)", style=estilo_menu,
                                               default=False, ).ask()
    if eliminar_transaccion:
        del gastos[id_elegido]
        os.system("clear")
        print(f"El gasto con ID: {id_elegido} fue eliminado")
        time.sleep(2)

# Programa.

while True:
    os.system("clear")
    eleccion_menu = questionary.select("Seleccione una opción para continuar",
                                       choices=menu,
                                       qmark="",
                                       instruction="(Utilizá las flechas)",
                                       erase_when_done=True,
                                       style=estilo_menu, ).ask()
    if eleccion_menu == "4. Salir.":
        break
    elif eleccion_menu == "1. Ver Gastos.":
        while True:
            os.system("clear")
            eleccion_menu_gastos = questionary.select("Seleccione una opción para continuar",
                                           choices=menu_ver_gastos,
                                           qmark="",
                                           instruction="(Utilizá las flechas)",
                                           erase_when_done=True,
                                           style=estilo_menu, ).ask()
            if eleccion_menu_gastos == "4. Volver al menu principal.":
                break
            elif eleccion_menu_gastos == "1. Ver gastos." :
                ver_gastos(gastos)
                questionary.press_any_key_to_continue("Presione cualquier tecla para volver al menú principal").ask()

            elif eleccion_menu_gastos == "2. Ver gasto por categoria.":
                ver_gastos_categorias(gastos)
                questionary.press_any_key_to_continue("Presione cualquier tecla para volver al menú principal").ask()

            elif eleccion_menu_gastos == "3. Ver promedio de gastos":
                promedio_gasto(gastos)
                questionary.press_any_key_to_continue("Presione cualquier tecla para volver al menú principal").ask()

    elif eleccion_menu == "2. Registrar Gasto.":
        contador_id = pantalla_registrar(contador_id)
    elif eleccion_menu == "3. Borrar Gasto.":
        borrar_gastos(gastos)
