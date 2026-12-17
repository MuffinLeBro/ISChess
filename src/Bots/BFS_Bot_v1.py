#   Be careful with modules to import from the root (don't forget the Bots.)
from Bots.ChessBotList import register_chess_bot
from Bots.BFS_BFSAlgo import bfs

#   Simply move the pawns forward and tries to capture as soon as possible
def chess_bot(player_sequence, board, time_budget, **kwargs):
    print(kwargs)
    color = player_sequence[1]
    for x in range(board.shape[0]-1):
        for y in range(board.shape[1]):
            bfs(board, (x,y), color)

    return (0,0), (0,0)

#   Example how to register the function
register_chess_bot("BFS_Bot_v1", chess_bot)