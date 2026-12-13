from prettytable import PrettyTable

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_photo():
    while True:
        id_photo = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if 1 <= id_photo <= 5000:
            return id_photo
        print('El ID de la foto debe estar entre 1 y 5000.')


def obtener_photos():
    tabla_photos = PrettyTable()
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return

    tabla_photo = PrettyTable()
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla_photo.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl'],
    ])
    print(tabla_photo)


def crear_photo():
    id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
    titulo = input('Título de la foto: ')
    url = input('URL de la foto: ')
    thumbnail_url = input('URL de la miniatura: ')

    post_photo(id_album, titulo, url, thumbnail_url)


def actualizar_photo():
    id_photo = _solicitar_id_photo()
    id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
    titulo = input('Nuevo título de la foto: ')
    url = input('Nueva URL de la foto: ')
    thumbnail_url = input('Nueva URL de la miniatura: ')

    update_photo(id_photo, id_album, titulo, url, thumbnail_url)


def eliminar_photo():
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)