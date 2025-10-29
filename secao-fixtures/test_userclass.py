import pytest
from userclass import UserHandle


@pytest.fixture
def user_fixture():
    # CRIA UMA INSTACIA FRESCA ONDE É LIMPA A CADA EXECUÇÃO
    return UserHandle()


def test_add_user(user_fixture):
    assert user_fixture.add_user('pedronauta', '123') == True
    assert user_fixture.get_user('pedronauta') == ('pedronauta', '123')


def test_add_duplicate_user(user_fixture):
    user_fixture.add_user('pedronauta', '123')
    with pytest.raises(Exception) as excinfo:
        user_fixture.add_user('pedronauta', '123')

    assert 'Usuario ja existe na base de dados' in str(excinfo)


def test_get_nonexistent_user(user_fixture):
    with pytest.raises(Exception) as excinfo:
        user_fixture.get_user('pedronauta')

    assert 'Usuario nao encontrado na base dados' in str(excinfo)
