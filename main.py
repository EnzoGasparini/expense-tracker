# Main Expense Tracker.
import random
from datetime import date
import questionary
from questionary import Style
import string


estilo_menu = Style([("selected", "noreverse"), ("highlighted", "reverse")])


# Functions

def main():  # Menu general
    print("1. Ver Gastos.")
    print("2. Registrar Gasto.")
    print("3. Borrar Gasto.")
    print("4. Salir")


hoy = date.today().strftime("%d/%m/%y")
gastos = {"01": ["05/12/26", 17500, "Salud", "Coca cola"], "02": ["05/12/26", 22000, "Electronica", "Coca cola"]}
categorias = ["Sin Especificar", "Mercado", "Salud", "Deporte", "Entretenimiento", "Otros"] #Que "Sin especificar" sea default depende de que este primero en la lista.
contador_id = 0         #Contador autoincrement para el ID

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


monto_de_gasto = float(questionary.text("Introduce el monto de la gasto: ",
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





def registro_gastos(monto, categoria, detalle,contador ):  # Funcion para registrar un gasto en el diccionario
    if monto > 0:
        contador += 1
        id = string.ascii_uppercase[categorias.index(cat_elegida)] + random.choice(string.ascii_uppercase) + str(contador)
        fecha = date.today().strftime("%d/%m/%y")
        gastos[id]= [fecha, monto, categoria, detalle]

registro_gastos(monto_de_gasto,cat_elegida,detalle_de_gasto,contador_id)

print(gastos)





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
