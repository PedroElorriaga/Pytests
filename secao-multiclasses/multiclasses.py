class SimulacaoApi:
    def get_user(self, id):
        return {'id': id, 'username': 'John Doe', 'status_code': 200}


class ApiService:
    def __init__(self, api):
        self.api = api

    def get_user_by_id(self, id):
        response = self.api.get_user(id)

        if response['status_code'] == 200:
            return response['username']

        raise Exception('Algo deu errado com sua solicitacao')


if __name__ == '__main__':
    service = ApiService(SimulacaoApi())
    service.get_user_by_id(1)
