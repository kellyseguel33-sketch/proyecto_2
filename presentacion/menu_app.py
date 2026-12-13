from auxiliares import grupos
from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post,
)
from presentacion.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment,
)
from presentacion.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)
from presentacion.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
)
from presentacion.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
)
from presentacion.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user,
)


def _menu_recurso(nombre_recurso, funciones):
    obtener_todos_fn, obtener_por_id_fn, crear_fn, actualizar_fn, eliminar_fn = funciones
    acciones = {
        "1": ("GET (todos)", obtener_todos_fn),
        "2": ("GET por ID", obtener_por_id_fn),
        "3": ("POST", crear_fn),
        "4": ("PUT", actualizar_fn),
        "5": ("DELETE", eliminar_fn),
    }

    while True:
        print(f"\n=== Operaciones de {nombre_recurso} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    _menu_recurso(
        "posts",
        (
            obtener_posts,
            obtener_post_por_id,
            crear_post,
            actualizar_post,
            eliminar_post,
        ),
    )


def menu_comments():
    _menu_recurso(
        "comments",
        (
            obtener_comments,
            obtener_comment_por_id,
            crear_comment,
            actualizar_comment,
            eliminar_comment,
        ),
    )


def menu_albums():
    _menu_recurso(
        "albums",
        (
            obtener_albums,
            obtener_album_por_id,
            crear_album,
            actualizar_album,
            eliminar_album,
        ),
    )


def menu_photos():
    _menu_recurso(
        "photos",
        (
            obtener_photos,
            obtener_photo_por_id,
            crear_photo,
            actualizar_photo,
            eliminar_photo,
        ),
    )


def menu_todos():
    _menu_recurso(
        "todos",
        (
            obtener_todos,
            obtener_todo_por_id,
            crear_todo,
            actualizar_todo,
            eliminar_todo,
        ),
    )


def menu_users():
    _menu_recurso(
        "users",
        (
            obtener_users,
            obtener_user_por_id,
            crear_user,
            actualizar_user,
            eliminar_user,
        ),
    )


def menu_principal():
    menus_por_grupo = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        seleccion = input("Seleccione el grupo de datos [1-6]: ").strip()
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo in menus_por_grupo:
                menus_por_grupo[grupo]()
                continue
            print(
                f"Las operaciones para '{grupo}' deben ser implementadas "
                "por los estudiantes."
            )
            return grupo

        print("Opción no válida. Intente nuevamente.")