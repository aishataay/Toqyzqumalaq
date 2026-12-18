"""
>>> distribute([9]*18, 0, None, None, 0,0)
(8, 0, 0)

>>> capture([9]*18, 3, 0, 0, 'player1')
(10, 0)

>>> boardd=[9]*18
>>> boardd[9]=3

>>> tuzdyq(boardd, 9, 35, 67, 'player1', None, None )
(38, 67, 9, None) 

>>> winnerTQ(82, 82, 'player2',[0]*18 )
True 

"""

board=[9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]
q1 = 0
q2 = 0
player = 'player1'
t1 = None
t2 = None

def distribute(board,index:int, t1, t2, q1, q2):
    assert board[index]>0 
    stones=board[index] 
    board[index]=1
    if stones==1:
        board[index]=0
    else:
        stones-=1 
    for i in range(stones):
        index += 1
        if index == 18:
            index = 0
        if index == t1:
            q1 += 1
        elif index == t2:
            q2 += 1
        else:
            board[index] += 1
    return index, q1, q2



def capture(board, index:int, q1:int, q2:int, player:str):
    if player == 'player1' and 9<=index<=17:
        if board[index]%2==0:
            q1+=board[index]
            board[index]=0
    if player == 'player2' and 0<=index<=8:
        if board[index]%2==0:
            q2+=board[index]
            board[index]=0
    return q1, q2

def tuzdyq(board, index:int, q1:int, q2:int, player:str, t1:int, t2:int):
    if t1 is None:
     if player == 'player1' and 9 <= index <= 16: #according to the rules 9 hole can't be tuzdyq!
        if board[index] == 3: 
            if t2 is None or index!=t2+9:
                q1 += board[index]
                board[index] = 0
                t1=index
    if t2 is None:
      if player == 'player2' and  0<= index <= 7: #according to the rules 9 hole can't be tuzdyq!
        if board[index] == 3: 
            if t1 is None or index!=t1-9:
                q2 += board[index]
                board[index] = 0
                t2=index
    return q1, q2, t1, t2

def winnerTQ(q1:int, q2:int, player:str, board):
    
    game_over=False

    if player=='player1' and sum(board[0:9])==0:
        q2+=sum(board[9:18])
        for i in range(9,18):
            board[i]=0
    elif player=='player2' and sum(board[9:18])==0:
        q1+=sum(board[0:9])
        for i in range(0,9):
            board[i]=0
    if q1==81 and q2==81:
        game_over=True
        print ('It is a draw!')
    elif q1>81:
        game_over=True
        print ('Player 1 is the winner! Congrats! You are real Kazakh!')
    elif q2>81:
        game_over=True
        print ('Player 2 is the winner! Congrats! You are real Kazakh!')
    return q1, q2, game_over
    

def display(board, q1:int, q2:int, player:str, t1, t2):
 
    print("The current board looks like")
    print("Player 2's Qazan: " , q2 )
    print("Player2's Board: ", board [9:18][::-1]) #https://stackoverflow.com/questions/31633635/what-is-the-meaning-of-inta-1-in-python we looked for [::-1] for reversion
    print("Player 1's Board: ",  board[0:9])


    print("Player 1's Qazan: ",  q1 )
    print('Current turn:', player)
    print("Player 1's tuzdyq is", t1)
    print("Player 2's tuzdyq is", t2)


def play(board, q1:int, q2:int, player:str, t1, t2):
    print("Welcome to the best strategic game in the World!") 
    player='player1'
    q1, q2, game_over = winnerTQ(q1, q2, player, board)
    while game_over==False:   
        display(board, q1, q2, player, t1, t2)
        index=int(input("Player, please enter the index of which hole you want to take balls from (you can only take from 0 to 8 if it's not tuzdyq if you are player 1 and you can only take from 9 to 17 if iys not tuzdyq if you are player 2):"))
        if player=='player1' and (index<0 or index>8):
            print('You chose wrong index! Please choose from 0 to 8')
            continue
        if player=='player2' and (index<9 or index>17):
            print('You chose wrong index! Please choose from 9 to 17')
            continue  
        if board[index]==0 or index==t1 or index==t2:
            print("Error! Your hole has 0 balls or it's not your hole (it's opponent's tuzdyq)")
            continue
    
        
        index, q1, q2 = distribute(board, index, t1, t2, q1, q2)
        q1, q2 = capture(board, index, q1, q2, player)
        
        q1, q2, t1, t2 = tuzdyq(board, index, q1, q2, player, t1, t2)
        
        display(board, q1, q2, player, t1, t2)

        if player=='player1':
            player= 'player2'
        else:
            player='player1'

        q1, q2, game_over = winnerTQ(q1, q2, player, board)


if __name__ == "__main__": #for computer functions
    play(board, q1, q2, player, t1, t2) 
        
def _test():
    import doctest
    result = doctest.testmod()
    # print "Result of doctest is:", result
    if result[0] == 0:
        print("Wahoo! Passed all " +str(result[1])+ " tests!")
    else:
        print("Rats!")

if __name__ == "__main__":
    _test()