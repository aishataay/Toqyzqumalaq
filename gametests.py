"""
>>> distribute([9]*18, 0, None, None, 0,0)
(8, 0, 0)

>>> boardd=[9]*18
>>> boardd[9]=10

>>> capture(boardd, 9, 0, 0, 'player1')
(10, 0)

>>> boarddd=[9]*18
>>> boarddd[9]=3

>>> tuzdyq(boarddd, 9, 35, 67, 'player1', None, None)
(38, 67, 9, None)

>>> winnerTQ(82, 82, 'player2',[0]*18 )
Player 1 is the winner! Congrats! You are real Kazakh!
(82, 82, True)

>>> posbmov([1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 4, 5, 6, 7, 0, 0, 1, 0], 'player2', 11, None)
[9, 10, 12, 13, 16]

>>> b = [9]*18
>>> simulateMove(b, 0, 0, 0, 'player1', None, None)
([1, 10, 10, 10, 10, 10, 10, 10, 10, 9, 9, 9, 9, 9, 9, 9, 9, 9], 0, 0, None, None)
>>> b == [9]*18
True

>>> minmax([6]*18, 22, 32, 'player2', None, None, 0)
10
"""
from togyzqumalaq import distribute, capture, tuzdyq, winnerTQ
from togyzqumalaqcomp import posbmov, simulateMove, minmax 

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