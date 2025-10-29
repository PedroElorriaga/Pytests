from requests import Response
import requests


def get_cep(cep: str) -> Response:
    cep_infos = requests.get(f'https://viacep.com.br/ws/{cep}/json/')
    return cep_infos
