class UserHandle:
    def __init__(self):
        self.users = {}

    def add_user(self, username, password):
        if username in self.users:
            raise Exception('Usuario ja existe na base de dados')

        self.users[username] = password
        return True

    def get_user(self, username):
        if username in self.users:
            for username, password in self.users.items():
                return (username, password)

        raise Exception('Usuario nao encontrado na base dados')


if __name__ == '__main__':
    user_instance = UserHandle()
    user_instance.add_user('pedronauta', '123')
    user_instance.add_user('pedro', '123')
    usuario = user_instance.get_user('pedronauta')
    print(usuario)  # {'123', 'pedronauta'}
    print(user_instance.users)
