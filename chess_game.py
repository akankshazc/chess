class ChessGame:
    def __init__(self, player_side='white'):
        # Prompt the player to choose their side
        self.player_side = player_side
        while self.player_side not in ["white", "black"]:
            print("Invalid choice. Please choose 'white' or 'black'.")
            self.player_side = input(
                "Choose your side (white/black): ").strip().lower()

        # Initialize the board as an 8x8 array
        # Each square is represented by a string (e.g., 'wP' for white pawn, 'bK' for black king)
        if self.player_side == "black":
            self.board = [
                ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR'],
                ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
                ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR']
            ]
        else:
            self.board = [
                ['bR', 'bN', 'bB', 'bQ', 'bK', 'bB', 'bN', 'bR'],
                ['bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP', 'bP'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['..', '..', '..', '..', '..', '..', '..', '..'],
                ['wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP', 'wP'],
                ['wR', 'wN', 'wB', 'wQ', 'wK', 'wB', 'wN', 'wR']
            ]

    def display_board(self):
        # Print the board in a readable format
        # Add a message indicating the player's side
        print(
            f"You are playing as {'White' if self.player_side == 'white' else 'Black'}.")
        for row in self.board:
            print(' '.join(row))


# Create a game instance and display the initial board
if __name__ == "__main__":
    game = ChessGame()
    game.display_board()
