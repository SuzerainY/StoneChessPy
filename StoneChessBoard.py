import pygame

class BoardSquare:
    def __init__(self, xStart, yStart, WidthHeight, IsWhite):
        self.xStart = xStart # x and y coordinates are for the top left corner of each square
        self.yStart = yStart
        self.WidthHeight = WidthHeight # single number for both width and heigh because square
        self.IsWhite = IsWhite # if not white, then black
    
    def CalculateCoordinates(x, y, IsWhite, ScreenWidth, ScreenHeight):
        if ScreenWidth <= ScreenHeight:
            WidthHeight = ScreenWidth // 8
        else:
            WidthHeight = ScreenHeight // 8
        
        xStart = x * WidthHeight
        yStart = y * WidthHeight

        return BoardSquare(xStart, yStart, WidthHeight, IsWhite)

    def GetSquareForPosition(ChessBoard, MousePosition):
        for row in range(len(ChessBoard)):
            if ChessBoard[row][0].yStart < MousePosition[1] < ChessBoard[row][0].yStart + ChessBoard[row][0].WidthHeight:
                for square in range(len(ChessBoard[row])):
                    if ChessBoard[row][square].xStart < MousePosition[0] < ChessBoard[row][square].xStart + ChessBoard[row][square].WidthHeight:
                        SelectedSquare = ChessBoard[row][square]
                        return SelectedSquare
    
    # create a 2D list with the coordinates and color for each square
    def CreateChessBoard(ChessBoard, ScreenWidth, ScreenHeight): # ChessBoard must be an empty list
        IsWhite = False # start with black
        for y in range(8):
            ChessRow = []
            IsWhite = not IsWhite # alternate to the next color (white or black) # the first square created is the top left (A8) which is white
            for x in range(8):
                ChessRow.append(BoardSquare.CalculateCoordinates(x, y, IsWhite, ScreenWidth, ScreenHeight)) # in pygame, (0,0) for (x, y) is the top left of our board (A8)
                IsWhite = not IsWhite # alternate to the next color (white or black)
            ChessBoard.append(ChessRow)
    
    Colors = {"White": (255, 255, 255), "LightBlue": (164, 219, 232), "LightBrown": (196, 164, 132), "DarkBrown": (52, 28, 2), "Black": (0, 0, 0)}