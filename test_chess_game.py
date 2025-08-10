from chess_game import ChessGame


def test_initial_board_white():
    game = ChessGame()

    expected_board = [
        ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR'],
        ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
        ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR']
    ]

    assert game.board == expected_board, "Initial board setup is incorrect!"


def test_initial_board_black():
    game = ChessGame(player_side='black')

    expected_board = [
        ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR'],
        ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['..', '..', '..', '..', '..', '..', '..', '..'],
        ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
        ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR']
    ]

    assert game.board == expected_board, "Initial board setup for black side is incorrect!"
