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
    pieceType = piece[0]
    pieceColor = piece[1]
    playerPiece = (pieceColor == playerColor)

    if pieceColor == 'w':
        pawnDir = 1
    else :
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

    def find_dir_from_pos(lineIncr, colIncr):
        moveDirection = []
        currentPos = (pieceLine + lineIncr, pieceCol + colIncr)
        while free(currentPos) or is_eatable(currentPos):
                moveDirection.append((piecePos, currentPos))
                if is_eatable(currentPos): 
                    break
                currentPos = (currentPos[0] + lineIncr, currentPos[1] + colIncr)
        return moveDirection

    def moove_axis():
        #Direction possible
        return[
            *find_dir_from_pos(1,0),
            *find_dir_from_pos(-1,0),
            *find_dir_from_pos(0,1),
            *find_dir_from_pos(0,-1)
        ]
    def diagonal_moove():
        return[
            *find_dir_from_pos(1,-1),
            *find_dir_from_pos(1,1),
            *find_dir_from_pos(-1,1),
            *find_dir_from_pos(-1,-1)
        ]

    possibleMove = []

    # pawn
    if pieceType == 'p':
        if free((pieceLine + pawnDir, pieceCol)):
            possibleMove.append((piecePos, (pieceLine + pawnDir, pieceCol)))
        if is_eatable((pieceLine + pawnDir, pieceCol + 1)):
            possibleMove.append((piecePos, (pieceLine + pawnDir, pieceCol + 1)))
        if is_eatable((pieceLine + pawnDir, pieceCol - 1)):
            possibleMove.append((piecePos, (pieceLine + pawnDir, pieceCol - 1)))
    #rock
    elif pieceType == 'r':
        possibleMove = [*possibleMove, *moove_axis()]

    # fou
    elif pieceType == 'b':
        possibleMove = [*possibleMove, *diagonal_moove()]
    # knight
    elif pieceType == 'n':
        possibleJumps = [(-2,1),(-1,2),(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1)]
        for dl, dc in possibleJumps:
            target = (pieceLine + dl, pieceCol + dc)
            if free(target) or is_eatable(target):
                possibleMove.append((piecePos, target))
    # Reine 
    elif pieceType == 'q':
        possibleMove = [*possibleMove, *moove_axis(),*diagonal_moove()]

    # roi
    elif pieceType == 'k':
        kingJumps = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
        for dl, dc in kingJumps:
            target = (pieceLine + dl, pieceCol + dc)
            if free(target) or is_eatable(target):
                possibleMove.append((piecePos, target))
    return possibleMove

