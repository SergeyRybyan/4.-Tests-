import requests
from OAuth import id_token


headers = {'Authorization': f'OAuth {id_token}'}


def url_create_folder(folder: str, headers: dict):
    params = {'path': folder}
    url = 'https://cloud-api.yandex.net/v1/disk/resources'
    response = requests.put(url, headers=headers, params=params)
    if response.status_code == 201:
        return "Папка создана"
    if response.status_code == 409:
        return "Папка существует"
    if response.status_code == 404:
        return "Папка не создана"
    if response.status_code == 401:
        return "Статус не авторизован"
    return response.status_code

# folder = input('Введите название папки: ')
# url_create_folder(folder, headers)
