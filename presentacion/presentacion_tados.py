from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_todos,
    get_todo_by_id,
    post_todo,
    update_todo,
    delete_todo,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_todo():
    while True:
        id_todo = _solicitar_entero('Ingrese ID de la tarea [1-200]: ')
        if 1 <= id_todo <= 200:
            return id_todo
        print('El ID de la tarea debe estar entre 1 y 200.')


def _solicitar_booleano(mensaje):
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ('s', 'si', 'sí', 'true', '1'):
            return True
        if valor in ('n', 'no', 'false', '0'):
            return False
        print('Ingrese un valor válido (s/n o true/false).')


def obtener_todos():
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla_todo.add_row([todo['id'], todo['userId'], todo['title'], todo['completed']])
    print(tabla_todo)


def crear_todo():
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = input('Título de la tarea: ')
    completada = _solicitar_booleano('¿Está completada? (s/n): ')

    post_todo(id_usuario, titulo, completada)


def actualizar_todo():
    id_todo = _solicitar_id_todo()
    id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
    titulo = input('Nuevo título de la tarea: ')
    completada = _solicitar_booleano('¿Está completada? (s/n): ')

    update_todo(id_todo, id_usuario, titulo, completada)


def eliminar_todo():
    id_todo = _solicitar_entero('Ingrese ID de la tarea: ')
    delete_todo(id_todo)