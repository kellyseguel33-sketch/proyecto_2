import requests
from prettytable import PrettyTable
from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def _formatear_address(address):
    if not isinstance(address, dict):
        return str(address)
    geo = address.get('geo', {})
    return (
        f"{address.get('street', '')}, {address.get('suite', '')}, "
        f"{address.get('city', '')} ({address.get('zipcode', '')}) "
        f"[{geo.get('lat', '')}, {geo.get('lng', '')}]"
    )


def _formatear_company(company):
    if not isinstance(company, dict):
        return str(company)
    return (
        f"{company.get('name', '')} | "
        f"{company.get('catchPhrase', '')} | "
        f"{company.get('bs', '')}"
    )


def get_users(tabla: PrettyTable):
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = [
            'Id',
            'Nombre',
            'Usuario',
            'Correo',
            'Dirección',
            'Teléfono',
            'Sitio web',
            'Empresa',
        ]
        tabla.max_width = {
            'Id': 8,
            'Nombre': 20,
            'Usuario': 15,
            'Correo': 22,
            'Dirección': 35,
            'Teléfono': 18,
            'Sitio web': 20,
            'Empresa': 35,
        }

        for user in respuesta.json():
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                _formatear_address(user.get('address')),
                user['phone'],
                user['website'],
                _formatear_company(user.get('company')),
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_user(name, username, email, address, phone, website, company):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company,
    }
    respuesta = requests.post(users_url, json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, address, phone, website, company):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company,
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')