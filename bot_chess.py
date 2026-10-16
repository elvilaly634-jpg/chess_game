import __main__ as chess


def search(depth,ai_turn):
    
    
    boards=chess.boards
    total_legal_mouves=[]
    print(boards)
    for i in range (64):
        for board in boards:
            if board&(1<<i):
                peace=chess.get_piece_at(i)[0]
                
                
                print(peace)
    
    