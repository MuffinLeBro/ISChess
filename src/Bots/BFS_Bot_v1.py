#   Be careful with modules to import from the root (don't forget the Bots.)
from Bots.ChessBotList import register_chess_bot
from Bots.BFS_Bot_moove import possible_moove

#   Simply move the pawns forward and tries to capture as soon as possible
def chess_bot(player_sequence, board, time_budget, **kwargs):
    print(kwargs)
    color = player_sequence[1]
    mooves = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            piece = board[x,y]
            if piece == '' or piece[1] != color:
                continue
            mooves.extend(possible_moove(board=board, piecePos=(x,y), playerColor=color))

    if not mooves:
        return (0,0),(0,0)

    # capture prioritaire pour l'isntant 
    for start, end in mooves:
        pieceTarget = board[end[0],start[0]]
        if pieceTarget != '' and pieceTarget[1] != color:
            return start, end
    return mooves[0]

#   Example how to register the function
register_chess_bot("BFS_Bot", chess_bot)