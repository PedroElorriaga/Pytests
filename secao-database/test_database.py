from database import save_user


def test_save_user(mocker):
    mock_connection = mocker.patch('sqlite3.connect')
    mock_cursor = mock_connection.return_value.cursor.return_value

    save_user('pedronauta', '123')

    mock_connection.assert_called_once_with('user.db')
    mock_cursor.execute.assert_called_once_with(
        'INSERT INTO users (username, password) VALUES (?, ?)', ('pedronauta', '123'))
