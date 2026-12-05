import copy

def stand_pos(line,column,color):
    if color == 'w':
        return (line,column)
    elif color == 'b':
        return (line, 7-column)

# retourne tous les mouvements possible qu'une pièce spécifiques peux faire sur le plateau
def possible_moove(board,piecePos,playerColor):
    pieceLine, pieceCol = piecePos
    piece = board[pieceLine, pieceCol] 
    pieceColor = piece[1]
    playerPiece = (pieceColor == playerColor)
    pawnDir = 0

    if playerPiece :
        pawnDir = 1
    else:
        pawnDir = -1
   
    def is_inside(pos):
        line,col = pos
        inLine = 0<= line <= 7
        inCol = 0 <= col <= 7
        return inLine and inCol

    def color_at(pos):
        if is_inside(pos) == False or board[pos[0], pos[1]] == '': 
            return ''
        else :
            return board[pos[0], pos[1]][1]
    
    def is_eatable(pos):
        posColor = color_at(pos)
        return posColor not in ('', pieceColor)
    
    def free(pos):
        if is_inside(pos) == False:
            return False
        else:
            return board[pos[0], pos[1]] == ''

    # Trouve un coup à jouer depuis la position actuelle d'un pion choisi
    def find_moves(lineIncrement, ColIncrement):
        moveDirection = [] 
        currentPosition = (pieceLine + lineIncrement, pieceCol + ColIncrement)
        while free(currentPosition) or is_eatable(currentPosition):
            moveDirection.append((piecePos,currentPosition))
            if is_eatable(currentPosition):
                break
            else :
                currentPosition = (currentPosition[0] + lineIncrement , currentPosition[1] + ColIncrement)
        return moveDirection


    