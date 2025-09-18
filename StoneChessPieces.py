import pygame

# all images for pieces are 800px by 800px
WhitePawnPNG = pygame.image.load('images/SetTwo/WhitePawn.png')
BlackPawnPNG = pygame.image.load('images/SetTwo/BlackPawn.png')
WhiteBishopPNG = pygame.image.load('images/SetTwo/WhiteBishop.png')
BlackBishopPNG = pygame.image.load('images/SetTwo/BlackBishop.png')
WhiteKnightPNG = pygame.image.load('images/SetTwo/WhiteKnight.png')
BlackKnightPNG = pygame.image.load('images/SetTwo/BlackKnight.png')
WhiteRookPNG = pygame.image.load('images/SetTwo/WhiteRook.png')
BlackRookPNG = pygame.image.load('images/SetTwo/BlackRook.png')
WhiteQueenPNG = pygame.image.load('images/SetTwo/WhiteQueen.png')
BlackQueenPNG = pygame.image.load('images/SetTwo/BlackQueen.png')
WhiteKingPNG = pygame.image.load('images/SetTwo/WhiteKing.png')
BlackKingPNG = pygame.image.load('images/SetTwo/BlackKing.png')

# ALWAYS MAINTAIN THIS ORDER (for the .pngIndex attribute of our pieces, this list of PNGs should always remain in this order)
FullResPNGs = [WhitePawnPNG, BlackPawnPNG, WhiteBishopPNG, BlackBishopPNG, WhiteKnightPNG, BlackKnightPNG, WhiteRookPNG, BlackRookPNG, WhiteQueenPNG, BlackQueenPNG, WhiteKingPNG, BlackKingPNG]
AllPNGs = []
for i in range(12):
    AllPNGs.append(None)

# resize images
# this will make the pawn and rook images approximately 2/3 the size of one square
# all other images approximately 4/5 the size of one square
def ResizeImages(ScreenWidth, ScreenHeight):
    if ScreenWidth <= ScreenHeight:
        ImageScale = ScreenWidth // 10
    else:
        ImageScale = ScreenHeight // 10
    for image in range(len(FullResPNGs)):
        AllPNGs[image] = pygame.transform.scale(FullResPNGs[image], (ImageScale, ImageScale)) # image scale for x and y in pixels

# use this method on image resize or similar events, need to refresh all pieces
def RefreshActivePieces(ActivePieces, BoardState, ChessBoard):
    for piece in range(len(ActivePieces)):
        SelectedPiece = ActivePieces[piece]
        for row in range(len(BoardState)):
            if SelectedPiece not in BoardState[row]:
                continue
            for square in range(len(BoardState[row])):
                if BoardState[row][square] == SelectedPiece:
                    SelectedSquare = ChessBoard[7 - row][square]
                    SelectedPiece.xPosition = SelectedSquare.xStart + (SelectedSquare.WidthHeight // 10)
                    SelectedPiece.yPosition = SelectedSquare.yStart + (SelectedSquare.WidthHeight // 10)
                    SelectedPiece.png = AllPNGs[SelectedPiece.pngIndex]
                    ActivePieces[piece] = SelectedPiece

# find out if we've clicked on a piece
def GetPieceForPosition(ActivePieces, MousePosition, WidthHeight):
    for piece in range(len(ActivePieces)):
        if (ActivePieces[piece].yPosition < MousePosition[1] < ActivePieces[piece].yPosition + WidthHeight) and (ActivePieces[piece].xPosition < MousePosition[0] < ActivePieces[piece].xPosition + WidthHeight):
            return ActivePieces[piece]

# display all pieces
def DisplayPieces(Screen, ActivePieces):
    for piece in range(len(ActivePieces)):
        Screen.blit(ActivePieces[piece].png, (ActivePieces[piece].xPosition, ActivePieces[piece].yPosition))

# region Pawn        
class Pawn:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex

    def CreatePawns(ActivePieces, ChessBoard):
        # will create white pawns on row 2 ( in pygame, row 2 is the indexed row 6 in ChessBoard, indexed row 1 in BoardState)
        IsWhite = True
        for square in range(len(ChessBoard[6])):
            PawnSquare = ChessBoard[6][square]
            xPosition = PawnSquare.xStart + (PawnSquare.WidthHeight // 10)
            yPosition = PawnSquare.yStart + (PawnSquare.WidthHeight // 10)
            pngIndex = 0
            ActivePieces.append(Pawn(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black pawns on row 7 (in pygame, row 7 is the indexed row 1 in ChessBoard, indexed row 6 in BoardState)
        IsWhite = False
        for square in range(len(ChessBoard[1])):
            PawnSquare = ChessBoard[1][square]
            xPosition = PawnSquare.xStart + (PawnSquare.WidthHeight // 10)
            yPosition = PawnSquare.yStart + (PawnSquare.WidthHeight // 10)
            pngIndex = 1
            ActivePieces.append(Pawn(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion

# region Bishop
class Bishop:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex
    
    def CreateBishops(ActivePieces, ChessBoard):
        # will create white bishops on row 1 (in pygame, row 1 is the indexed row 7 in ChessBoard, indexed row 0 in BoardState)
        IsWhite = True
        pngIndex = 2
        BishopSquare = ChessBoard[7][2]
        xPosition = BishopSquare.xStart + (BishopSquare.WidthHeight // 10)
        yPosition = BishopSquare.yStart + (BishopSquare.WidthHeight // 10)
        ActivePieces.append(Bishop(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        BishopSquare = ChessBoard[7][5]
        xPosition = BishopSquare.xStart + (BishopSquare.WidthHeight // 10)
        yPosition = BishopSquare.yStart + (BishopSquare.WidthHeight // 10)
        ActivePieces.append(Bishop(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black bishops on row 8 (in pygame, row 8 is the indexed row 0 in ChessBoard, indexed row 7 in BoardState)
        IsWhite = False
        pngIndex = 3
        BishopSquare = ChessBoard[0][2]
        xPosition = BishopSquare.xStart + (BishopSquare.WidthHeight // 10)
        yPosition = BishopSquare.yStart + (BishopSquare.WidthHeight // 10)
        ActivePieces.append(Bishop(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        BishopSquare = ChessBoard[0][5]
        xPosition = BishopSquare.xStart + (BishopSquare.WidthHeight // 10)
        yPosition = BishopSquare.yStart + (BishopSquare.WidthHeight // 10)
        ActivePieces.append(Bishop(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion

# region Knight
class Knight:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex
    
    def CreateKnights(ActivePieces, ChessBoard):
        # will create white knights on row 1 (in pygame, row 1 is the indexed row 7 in ChessBoard, indexed row 0 in BoardState)
        IsWhite = True
        pngIndex = 4
        KnightSquare = ChessBoard[7][1]
        xPosition = KnightSquare.xStart + (KnightSquare.WidthHeight // 10)
        yPosition = KnightSquare.yStart + (KnightSquare.WidthHeight // 10)
        ActivePieces.append(Knight(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        KnightSquare = ChessBoard[7][6]
        xPosition = KnightSquare.xStart + (KnightSquare.WidthHeight // 10)
        yPosition = KnightSquare.yStart + (KnightSquare.WidthHeight // 10)
        ActivePieces.append(Knight(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black knights on row 8 (in pygame, row 8 is the indexed row 0 in ChessBoard, indexed row 7 in BoardState)
        IsWhite = False
        pngIndex = 5
        KnightSquare = ChessBoard[0][1]
        xPosition = KnightSquare.xStart + (KnightSquare.WidthHeight // 10)
        yPosition = KnightSquare.yStart + (KnightSquare.WidthHeight // 10)
        ActivePieces.append(Knight(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        KnightSquare = ChessBoard[0][6]
        xPosition = KnightSquare.xStart + (KnightSquare.WidthHeight // 10)
        yPosition = KnightSquare.yStart + (KnightSquare.WidthHeight // 10)
        ActivePieces.append(Knight(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion

# region Rook
class Rook:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex
    
    def CreateRooks(ActivePieces, ChessBoard):
        # will create white rooks on row 1 (in pygame, row 1 is the indexed row 7 in ChessBoard, indexed row 0 in BoardState)
        IsWhite = True
        pngIndex = 6
        RookSquare = ChessBoard[7][0]
        xPosition = RookSquare.xStart + (RookSquare.WidthHeight // 10)
        yPosition = RookSquare.yStart + (RookSquare.WidthHeight // 10)
        ActivePieces.append(Rook(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        RookSquare = ChessBoard[7][7]
        xPosition = RookSquare.xStart + (RookSquare.WidthHeight // 10)
        yPosition = RookSquare.yStart + (RookSquare.WidthHeight // 10)
        ActivePieces.append(Rook(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black rooks on row 8 (in pygame, row 8 is the indexed row 0 in ChessBoard, indexed row 7 in BoardState)
        IsWhite = False
        pngIndex = 7
        RookSquare = ChessBoard[0][0]
        xPosition = RookSquare.xStart + (RookSquare.WidthHeight // 10)
        yPosition = RookSquare.yStart + (RookSquare.WidthHeight // 10)
        ActivePieces.append(Rook(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
        RookSquare = ChessBoard[0][7]
        xPosition = RookSquare.xStart + (RookSquare.WidthHeight // 10)
        yPosition = RookSquare.yStart + (RookSquare.WidthHeight // 10)
        ActivePieces.append(Rook(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion

# region Queen
class Queen:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex
    
    def CreateQueens(ActivePieces, ChessBoard):
        # will create white queen on row 1 (in pygame, row 1 is the indexed row 7 in ChessBoard, indexed row 0 in BoardState)
        IsWhite = True
        pngIndex = 8
        QueenSquare = ChessBoard[7][3]
        xPosition = QueenSquare.xStart + (QueenSquare.WidthHeight // 10)
        yPosition = QueenSquare.yStart + (QueenSquare.WidthHeight // 10)
        ActivePieces.append(Queen(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black queen on row 8 (in pygame, row 8 is the indexed row 0 in ChessBoard, indexed row 7 in BoardState)
        IsWhite = False
        pngIndex = 9
        QueenSquare = ChessBoard[0][3]
        xPosition = QueenSquare.xStart + (QueenSquare.WidthHeight // 10)
        yPosition = QueenSquare.yStart + (QueenSquare.WidthHeight // 10)
        ActivePieces.append(Queen(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion

# region King
class King:
    def __init__(self, png, xPosition, yPosition, IsWhite, pngIndex):
        self.xPosition = xPosition
        self.yPosition = yPosition
        self.IsWhite = IsWhite
        self.png = png
        self.pngIndex = pngIndex
    
    def CreateKings(ActivePieces, ChessBoard):
        # will create white king on row 1 (in pygame, row 1 is the indexed row 7 in ChessBoard, indexed row 0 in BoardState)
        IsWhite = True
        pngIndex = 10
        KingSquare = ChessBoard[7][4]
        xPosition = KingSquare.xStart + (KingSquare.WidthHeight // 10)
        yPosition = KingSquare.yStart + (KingSquare.WidthHeight // 10)
        ActivePieces.append(King(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))

        # will create black king on row 8 (in pygame, row 8 is the indexed row 0 in ChessBoard, indexed row 7 in BoardState)
        IsWhite = False
        pngIndex = 11
        KingSquare = ChessBoard[0][4]
        xPosition = KingSquare.xStart + (KingSquare.WidthHeight // 10)
        yPosition = KingSquare.yStart + (KingSquare.WidthHeight // 10)
        ActivePieces.append(King(AllPNGs[pngIndex], xPosition, yPosition, IsWhite, pngIndex))
# endregion