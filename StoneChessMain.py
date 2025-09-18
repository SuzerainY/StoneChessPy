# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# region import modules
import chess
import pygame
from pygame.locals import (MOUSEBUTTONDOWN, MOUSEBUTTONUP, K_ESCAPE, KEYDOWN, VIDEORESIZE, QUIT)
import StoneChessBoard
import StoneChessPieces
# endregion
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# region setup application and variables
# pygame clock for framerate
Clock = pygame.time.Clock()

# update the display
def UpdateDisplay(Clock):
    pygame.display.flip()
    Clock.tick(60)

# pygame event buttons (left mouse and right mouse)
LEFT = 1
RIGHT = 3

pygame.init()

# create the application window display
ScreenWidth = 800
ScreenHeight = 800
Screen = pygame.display.set_mode((ScreenWidth, ScreenHeight), pygame.RESIZABLE)
pygame.display.set_caption("StoneChessPy")

# find the WidthHeight for each square on the board
def SolveWidthHeight(ScreenWidth, ScreenHeight):
    if ScreenWidth <= ScreenHeight:
        WidthHeight = ScreenWidth // 8
    else:
        WidthHeight = ScreenHeight // 8
    return WidthHeight
WidthHeight = SolveWidthHeight(ScreenWidth, ScreenHeight)

# resize our images to the display
StoneChessPieces.ResizeImages(ScreenWidth, ScreenHeight)

ColorWhite = StoneChessBoard.BoardSquare.Colors["White"]
ColorBlack = StoneChessBoard.BoardSquare.Colors["LightBrown"]
HighlightColor = StoneChessBoard.BoardSquare.Colors["LightBlue"]
Transparent = (0, 0, 0 , 0) # use to make images invisible

HighlightedSquares = [] # list of squares currently highlighted
# endregion
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# region create board and pieces
# create the Chess Board
ChessBoard = []
StoneChessBoard.BoardSquare.CreateChessBoard(ChessBoard, ScreenWidth, ScreenHeight) # method to populate ChessBoard[]
# for every square in the chessboard, set it's color to the black or white color and display it
def DrawBoard(ChessBoard, ColorWhite, ColorBlack, HighlightedSquares):
    for row in range(len(ChessBoard)):
        for square in range(len(ChessBoard[row])):
            SquareSurface = pygame.Surface((ChessBoard[row][square].WidthHeight, ChessBoard[row][square].WidthHeight))

            if ChessBoard[row][square] in HighlightedSquares:
                SquareSurface.fill(HighlightColor)
            elif ChessBoard[row][square].IsWhite:
                SquareSurface.fill(ColorWhite) # change white's color here
            else:
                SquareSurface.fill(ColorBlack) # change black's color here
            
            Screen.blit(SquareSurface, (ChessBoard[row][square].xStart, ChessBoard[row][square].yStart))

# create the Chess Pieces
BoardState = [[] for i in range(8)] # 8 rows of pieces as a 2d array
# fill every position in the board with None
for i in range(len(BoardState)):
    for u in range(8):
        BoardState[i].append(None)

# we will use this method to update the BoardState after any change in piece position
def GenerateBoardState(ActivePieces, ChessBoard, BoardState):
    # set all board squares to None in BoardState before adding pieces to their positions
    for i in range(len(BoardState)):
        for u in range(len(BoardState[i])):
            BoardState[i][u] = None

    # check the position of every piece and add it to the relative position on the board
    for piece in range(len(ActivePieces)):
        SelectedSquare = StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, [ActivePieces[piece].xPosition, ActivePieces[piece].yPosition])
        for row in range(len(ChessBoard)):
            if SelectedSquare not in ChessBoard[row]:
                continue
            else:
                for square in range(len(ChessBoard[row])):
                    if SelectedSquare == ChessBoard[row][square]:
                        BoardState[7 - row][square] = ActivePieces[piece]

# we will use this method to find out if a square is occupied and remove that piece from ActivePieces
# use case for when we are placing a piece ontop of an occupied position
def ValidateBoardState(ActivePieces, SelectedPiece, ChessBoard, BoardState):
    SelectedSquare = StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, [SelectedPiece.xPosition, SelectedPiece.yPosition])
    for row in range(len(ChessBoard)):
        if SelectedSquare not in ChessBoard[row]:
            continue
        else:
            for square in range(len(ChessBoard[row])):
                if (SelectedSquare == ChessBoard[row][square]) and (BoardState[7 - row][square]): # this is the square we selected and it is not None (there is a piece here)
                    ActivePieces.remove(BoardState[7 - row][square])
                    BoardState[7 - row][square] = None

# validate any change in the BoardState by calling ValidateBoardState and GenerateBoardState
# we call them together very often, so I'm throwing them into one method here
def UpdateBoardState(ActivePieces, SelectedPiece, ChessBoard, BoardState):
    ValidateBoardState(ActivePieces, SelectedPiece, ChessBoard, BoardState)
    GenerateBoardState(ActivePieces, ChessBoard, BoardState)

# list of all currently active pieces on the board
ActivePieces = []

# used to recreate all pieces staged for Turn 1 (Start of new game)
def CreatePieces(ActivePieces, ChessBoard):
    StoneChessPieces.Pawn.CreatePawns(ActivePieces, ChessBoard)
    StoneChessPieces.Bishop.CreateBishops(ActivePieces, ChessBoard)
    StoneChessPieces.Knight.CreateKnights(ActivePieces, ChessBoard)
    StoneChessPieces.Rook.CreateRooks(ActivePieces, ChessBoard)
    StoneChessPieces.Queen.CreateQueens(ActivePieces, ChessBoard)
    StoneChessPieces.King.CreateKings(ActivePieces, ChessBoard)

# generate the pieces
CreatePieces(ActivePieces, ChessBoard)

# generate the BoardState
GenerateBoardState(ActivePieces, ChessBoard, BoardState)

# endregion
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# region Handling Event Methods

# call this to check if we are holding a piece to move around the board
# if we have left-clicked on a piece, the piece should track the mouse position until released with MOUSEBUTTONUP
# if we have released the piece on a valid square, place the piece on that square
def LeftClickPiece(MousePosition, LeftClickDown):
    if StoneChessPieces.GetPieceForPosition(ActivePieces, MousePosition, WidthHeight): # if we have selected a piece
        OriginalPiecePosition = StoneChessPieces.GetPieceForPosition(ActivePieces, MousePosition, WidthHeight) # we will add the original position back if SelectedPiece is placed on an invalid square
        OriginalSquare = StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, [OriginalPiecePosition.xPosition, OriginalPiecePosition.yPosition]) # the square the piece is starting at
        SelectedPiece = StoneChessPieces.GetPieceForPosition(ActivePieces, MousePosition, WidthHeight) # store the selected piece we will be moving
        ActivePieces.remove(SelectedPiece)
        # while holding the piece, the piece should track the position of the mouse
        while LeftClickDown:

            # the piece should follow the mouse position
            MovingPosition = pygame.mouse.get_pos()
            SelectedPiece.xPosition, SelectedPiece.yPosition = MovingPosition[0], MovingPosition[1]

            DrawBoard(ChessBoard, ColorWhite, ColorBlack, HighlightedSquares) # redraw the chessboard
            StoneChessPieces.DisplayPieces(Screen, ActivePieces) # redraw the pieces

            # center the image of the piece onto the mouse cursor and draw the piece we are currently moving
            Screen.blit(SelectedPiece.png, (SelectedPiece.xPosition - (WidthHeight // 2.5), SelectedPiece.yPosition - (WidthHeight // 2.5)))

            for event in pygame.event.get():
                # check that we are placing the piece on a valid position and either place it on that position or if not, reset
                if event.type == MOUSEBUTTONUP and event.button == LEFT:
                    MousePosition = pygame.mouse.get_pos()
                    
                    # if we are not on a valid square, add the orignial piece location and break the while loop
                    if not StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition):
                        ActivePieces.append(OriginalPiecePosition)
                        LeftClickDown = False
                        break
                    
                    # if we are on a valid square, set the SelectedPiece x and y coordinates to this new square
                    SelectedSquare = StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition)
                    
                    SelectedPiece.xPosition = SelectedSquare.xStart + (WidthHeight // 10)
                    SelectedPiece.yPosition = SelectedSquare.yStart + (WidthHeight // 10)
                    ActivePieces.append(SelectedPiece)

                    # if we place the piece back onto it's original square, do nothing and break out of the loop
                    if SelectedSquare == OriginalSquare:
                        GenerateBoardState(ActivePieces, ChessBoard, BoardState)
                        LeftClickDown = False
                        break

                    # update the BoardState
                    UpdateBoardState(ActivePieces, SelectedPiece, ChessBoard, BoardState)

                    LeftClickDown = False # if the left-click button is released, the piece no longer tracks the position of the mouse
            
            # display the update
            UpdateDisplay(Clock)

# call this method for right-click
def HandleRightClick(MousePosition):
    # if we have right-clicked somewhere that is not a valid square of our 8x8 board, disregard the click
    if not StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition):
        return False

    # if this square is highlighted, remove it from our highlighted squares
    if StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition) in HighlightedSquares:
        HighlightedSquares.remove(StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition))
        return False

    # add the selected square to our highlighted squares
    HighlightedSquares.append(StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition))
    return True

# call this method when the window is resized
def HandleWindowResize():
    ScreenWidth, ScreenHeight = pygame.display.get_surface().get_size()
    WidthHeight = SolveWidthHeight(ScreenWidth, ScreenHeight)

    # recreate the newly sized ChessBoard
    ChessBoard.clear()
    StoneChessBoard.BoardSquare.CreateChessBoard(ChessBoard, ScreenWidth, ScreenHeight)

    # resize the images and recreate all of the pieces
    StoneChessPieces.ResizeImages(ScreenWidth, ScreenHeight)
    StoneChessPieces.RefreshActivePieces(ActivePieces, BoardState, ChessBoard)

    # regenerate the BoardState
    GenerateBoardState(ActivePieces, ChessBoard, BoardState)
    return WidthHeight
# endregion
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# region MAIN
DrawBoard(ChessBoard, ColorWhite, ColorBlack, HighlightedSquares)
UpdateDisplay(Clock)
AppOpen = True
while AppOpen:

    # application events and how to deal with
    for event in pygame.event.get():

        # if the escape key is pressed, close the application
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                AppOpen = False

        # event Right Click
        elif event.type == MOUSEBUTTONDOWN and event.button == RIGHT:
            MousePosition = pygame.mouse.get_pos()

            # RightClick returns False to end event and move to next or True if method fully completed
            if not HandleRightClick(MousePosition):
                continue

        # event Left Click
        elif event.type == MOUSEBUTTONDOWN and event.button == LEFT:
            LeftClickDown = True
            MousePosition = pygame.mouse.get_pos()

            # if we have left-clicked somewhere that is not a valid square of our 8x8 grid, disregard the click
            if not StoneChessBoard.BoardSquare.GetSquareForPosition(ChessBoard, MousePosition):
                break

            # unhighlight all currently highlighted squares
            HighlightedSquares.clear()

            # check if we have grabbed a piece and handle the event if so
            LeftClickPiece(MousePosition, LeftClickDown)

        # event Window Resize
        elif event.type == VIDEORESIZE:
            # resize all the pieces and board
            HandleWindowResize()

        # if application X is clicked on with mouse, close the application
        elif event.type == QUIT:
            AppOpen = False

    # redraw the board and the pieces
    DrawBoard(ChessBoard, ColorWhite, ColorBlack, HighlightedSquares)
    StoneChessPieces.DisplayPieces(Screen, ActivePieces)

    UpdateDisplay(Clock)
# endregion
# -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------