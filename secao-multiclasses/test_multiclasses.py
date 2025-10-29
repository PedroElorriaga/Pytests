from multiclasses import ApiService, SimulacaoApi


def test_get_user_by_id(mocker):
    mock_api = mocker.Mock()  # CRIA UM OBJETO(INSTANCIA), FICTICIO
    mock_api.get_user.return_value = {
        'id': 2, 'username': 'Pedronauta', 'status_code': 200}

    service = ApiService(mock_api)
    response = service.get_user_by_id(2)

    mock_api.get_user.assert_called_once_with(2)

    assert response == 'Pedronauta'
