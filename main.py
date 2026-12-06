# Main Expense Tracker.
from datetime import date
import questionary


# Functions

def main():  # Menu general
    print("1. Ver Gastos.")
    print("2. Registrar Gasto.")
    print("3. Borrar Gasto.")
    print("4. Salir")

hoy = date.today().strftime("%d/%m/%y")
gastos = {"01": ["05/12/26", 17500, "Salud", "Coca cola"], "02": ["05/12/26", 22000, "Electronica", "Coca cola"]}
categorias = ["Mercado", "Salud", "Deporte", "Entretenimiento", "Otros"]


def menu_categorias(lista_categorias):
    cat_elegida = questionary.select(
        "Seleccione una categoria para continuar",
        choices=lista_categorias,
        qmark="",
        instruction="(Utilizá las flechas)",
        erase_when_done=True,
    ).ask()
    print(f"Categoria seleccionada: {cat_elegida}")
    return cat_elegida

menu_categorias(categorias)


def registro_gastos(monto, categoria, detalle, lista_categorias):  # Funcion para registrar un gasto en el diccionario
    for i in range(len(categorias)):
        print(categorias[i])



#registro_gastos(1500,"Mercado","Coca cola",categorias)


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



