from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_users,
    get_user_by_id,
    post_user,
    update_user,
    delete_user,
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_user():
    while True:
        id_user = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_user <= 10:
            return id_user
        print('El ID del usuario debe estar entre 1 y 10.')


def _solicitar_datos_user(prefijo=''):
    etiqueta = f'{prefijo} ' if prefijo else ''
    name = input(f'Nombre{(" " + etiqueta.strip()) if etiqueta else ""}: ')
    username = input(f'Nombre de usuario{(" " + etiqueta.strip()) if etiqueta else ""}: ')
    email = input(f'Correo electrónico{(" " + etiqueta.strip()) if etiqueta else ""}: ')

    street = input('Calle (address.street): ')
    suite = input('Departamento/Suite (address.suite): ')
    city = input('Ciudad (address.city): ')
    zipcode = input('Código postal (address.zipcode): ')
    lat = input('Latitud (address.geo.lat): ')
    lng = input('Longitud (address.geo.lng): ')

    phone = input(f'Teléfono{(" " + etiqueta.strip()) if etiqueta else ""}: ')
    website = input(f'Sitio web{(" " + etiqueta.strip()) if etiqueta else ""}: ')

    company_name = input('Nombre de empresa (company.name): ')
    catch_phrase = input('Eslogan (company.catchPhrase): ')
    bs = input('Rubro/BS (company.bs): ')

    address = {
        'street': street,
        'suite': suite,
        'city': city,
        'zipcode': zipcode,
        'geo': {
            'lat': lat,
            'lng': lng,
        },
    }
    company = {
        'name': company_name,
        'catchPhrase': catch_phrase,
        'bs': bs,
    }
    return name, username, email, address, phone, website, company


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    address = user.get('address', {})
    geo = address.get('geo', {})
    company = user.get('company', {})

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = [
        'Id',
        'Nombre',
        'Usuario',
        'Correo',
        'Dirección',
        'Teléfono',
        'Sitio web',
        'Empresa',
    ]
    tabla_user.add_row([
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        (
            f"{address.get('street', '')}, {address.get('suite', '')}, "
            f"{address.get('city', '')} ({address.get('zipcode', '')}) "
            f"[{geo.get('lat', '')}, {geo.get('lng', '')}]"
        ),
        user['phone'],
        user['website'],
        (
            f"{company.get('name', '')} | "
            f"{company.get('catchPhrase', '')} | "
            f"{company.get('bs', '')}"
        ),
    ])
    print(tabla_user)


def crear_user():
    datos = _solicitar_datos_user()
    post_user(*datos)


def actualizar_user():
    id_user = _solicitar_id_user()
    datos = _solicitar_datos_user('nuevo')
    update_user(id_user, *datos)


def eliminar_user():
    id_user = _solicitar_id_user()
    delete_user(id_user)