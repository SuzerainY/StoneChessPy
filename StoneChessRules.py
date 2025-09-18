import pygame
import chess
import StoneChessPieces

class GameOfChess:
    # class to hold rules and validation parameters of Chess
    
    # use this method to validate a valid move
    def MoveIsValid(SelectedPiece, SelectedSquare, BoardState):
        if isinstance(SelectedPiece, StoneChessPieces.Pawn):
            return True
        elif isinstance(SelectedPiece, StoneChessPieces.Bishop):
            return True
        elif isinstance(SelectedPiece, StoneChessPieces.Knight):
            return True
        elif isinstance(SelectedPiece, StoneChessPieces.Rook):
            return True
        elif isinstance(SelectedPiece, StoneChessPieces.Queen):
            return True
        elif isinstance(SelectedPiece, StoneChessPieces.King):
            return True
        return False

    # ALL RULES OF CHESS
    # 1. White Moves First and then turns alternate between colors
    # 2. Each color can only castle 1 time | it must be that king's 1st move and it must be that rook's 1st move
    # PAWNS
    # 3. Pawns can only move forwards 1 square unless it is their 1st move, then they can move forwards 2 squares
    # 4. Pawns can only move to vacant squares | cannot move forwards if they are at the end of the board or if there is another piece on that square
    # 5. Pawns can only capture enemy pieces if the piece is one-diagonal forwards to them | 1 up and 1 left/right
    # 6. Pawns can capture enemy pawns if the enemy pawn has just exercised its 2-square first move and lands directly next to the attacking pawn | the pawn attacks one-diagonal, landing on vacant square behind enemy pawn
    # 7. Pawns can promote to any piece other than a pawn or king if it lands on the last row of the board
    # BISHOPS
    # 8. Bishops can only move diagonally to vacant squares | they remain on the color they start the game on in this way
    # 9. Bishops can only capture enemy pieces on the same diagonals as them
    # KNIGHTS
    # 10. Knights can only move to the nearest square that is not on the same row, column, or diagonal to it | 1 square horizontal and 2 squares vertical or vice versa
    # 11. Knights can only capture enemy pieces on these squares
    # ROOKS
    # 12. Rooks can only move to vacant horizontal/vertical squares
    # 13. Rooks can only capture enemy pieces on the same row or column as them
    # 14. Rooks can castle with the King on their 1st move of the game | Column A rooks move to Column D (3 squares right) | Column H rooks move to Column F (2 squares left)
    # QUEENS
    # 15. Queens can move to any vacant horizontal/vertical/diagonal
    # 16. Queens can only attack enemy pieces on the same horizontal/vertical/diagonal as them
    # KINGS
    # 17. Kings can only move 1 square to any vacant horizontal/vertical/diagonal
    # 18. Kings can only attack enemy pieces 1 square from them
    # 19. Kings cannot move to any square which puts them under attack from any enemy piece
    # 20. Kings can castle with a Rook on their 1st move of the game | Castling with Column A Rook, King moves to Column C (2 squares left) | Castling with Column H Rook, King moves to Column G (2 squares right)