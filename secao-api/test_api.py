from apicep import get_cep

data_mock = {
    "cep": "06449-410",
    "logradouro": "Rua Urânia",
    "complemento": "",
    "unidade": "",
    "bairro": "Parque Viana",
    "localidade": "Barueri",
    "uf": "SP",
    "estado": "São Paulo",
    "regiao": "Sudeste",
    "ibge": "3505708",
    "gia": "2069",
    "ddd": "11",
    "siafi": "6213"
}


def test_api_cep(mocker):  # PARA USAR O mocker INSTALE O pytest-mock
    # patch SIGNIFICA QUE EU ESTOU CRIANDO UM RETORNO DE MENTIRA
    mock_get_cep = mocker.patch('requests.get')
    mock_get_cep.return_value.json.return_value = {
        "cep": "06449-410",
        "logradouro": "Rua Urânia",
        "complemento": "",
        "unidade": "",
        "bairro": "Parque Viana",
        "localidade": "Barueri",
        "uf": "SP",
        "estado": "São Paulo",
        "regiao": "Sudeste",
        "ibge": "3505708",
        "gia": "2069",
        "ddd": "11",
        "siafi": "6213"
    }
    mock_get_cep.return_value.status_code = 200

    response = get_cep('06449410')

    assert response.status_code == 200
    assert response.json() == data_mock
