
from togyzqumalaqcomp import minmax, posbmov, simulateMove, play 

def UI_list(board, q1, q2):
    file2 = open("GameDemo.txt", "a")
    file2.write("\n" + str(board))
    file2.write("\nPlayer 1's Qazan: " + str(q1))
    file2.write("\nPlayer 2's Qazan: " + str(q2))
    file2.close()
UI_list() #It's not working((. We wanted to try with way from lab 5, but decided to play one game from togyzqumalaqcomp instead and save it