from togyzqumalaq import distribute, capture, tuzdyq, winnerTQ, display


def posbmov(board, player, t1, t2):
    moves = []

    for i in range(0, 9):
        if player == 'player1' and board[i] > 0 and i != t1 and i != t2:
            moves.append(i)
    for i in range(9, 18):
        if player == "player2"and board[i]>0 and i != t1 and i != t2:
            moves.append(i)
    return moves

def simulateMove(board, index, q1, q2, player, t1, t2):
    newb=board[:]
    index, q1, q2 = distribute(newb, index, t1, t2, q1, q2)
    q1, q2 = capture(newb, index, q1, q2, player)
    q1, q2, t1, t2 = tuzdyq(newb, index, q1, q2, player, t1, t2)
    return newb, q1, q2, t1, t2

def minmax(board, q1, q2, player, t1, t2, next:int):
    scores=[]
    win=162
    loss=-162
    draw=0
    if player == 'player1' and sum(board[0:9]) == 0:
        q2 += sum(board[9:18])
    elif player == 'player2' and sum(board[9:18]) == 0:
        q1 += sum(board[0:9])
    if q2>81:
        return win
    elif q1>81:
        return loss
    elif q1==81 and q2==81:
        return draw
    if player=='player1':
        nextplayer='player2'
    if player =='player2':
        nextplayer='player1'
    if next==0:
        return q2-q1
    moves= posbmov(board, player, t1, t2)
    for index in moves:
        newb, newq1, newq2, newt1, newt2 = simulateMove(board, index, q1, q2, player, t1, t2)
        score= minmax(newb, newq1, newq2,nextplayer, newt1, newt2, next-1)
        scores.append(score)
    if player=='player2':
        return max(scores)
    else:
        return min(scores)

def play(board, q1, q2, player, t1, t2):
    assert sum(board)+q1+q2==162
    q1, q2, game_over = winnerTQ(q1, q2, player, board)

    while game_over == False:
        display(board, q1, q2, player, t1, t2)

        if player =='player1':
            index=int(input('Please, choose a pit between 0 to 8:')) # Human chooses a pit using input()
            moves = posbmov(board, player, t1, t2) # Validate the selected pit
            if index not in moves:
                print('Invalid move! Please try again. Choose between 0 to 8')
                continue 
        else:
            moves=posbmov(board, player, t1, t2)
            scores=[]
            for index in moves:
                newb, newq1, newq2, newt1, newt2 = simulateMove(board, index, q1, q2, player, t1, t2)   # Computer chooses a pit using minmax()
                score = minmax(newb, newq1, newq2, 'player1', newt1, newt2, 2)
                scores.append(score)
            best=max(scores)
            position= scores.index(best)
            index=moves[position]
            print('Computer chooses pit:', index)
        index, q1, q2= distribute(board, index, t1, t2, q1, q2)
        q1, q2=capture(board, index, q1, q2, player)
        q1, q2, t1, t2 = tuzdyq(board, index, q1, q2, player, t1, t2)
        if player == 'player1':
            player='player2'
        else:
            player = 'player1'
        q1, q2, game_over=winnerTQ(q1, q2, player, board)
        
q1 = 0
q2 = 0
player = 'player1'
t1 = None
t2 = None
board=[9]*18

if __name__ == "__main__":
    play(board, q1, q2, player, t1, t2)



