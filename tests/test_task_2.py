import pytest
from src.task_2 import url_create_folder
from OAuth import id_token


@pytest.mark.parametrize(
    'folder, headers, expected',
    [
        ("55", {'Authorization': f'OAuth {id_token}'}, "Папка создана"),
        ("55", {'Authorization': f'OAuth {id_token}'}, "Папка существует"),
        (".", {'Authorization': f'OAuth {id_token}'}, "Папка не создана"),
        ("55", {'Authorization': f'OAuth {id_token+'svsv'}'},
         "Статус не авторизован")
    ]
)
def test_url_create_folder(folder, headers, expected):
    assert url_create_folder(folder, headers) == expected
