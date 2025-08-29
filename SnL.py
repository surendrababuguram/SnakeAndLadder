import random
import pandas as pd

p1 = 0
p2 = 0
p3 = 0
p4 = 0
players = [p1,p2,p3,p4]
p1p = []
p2p = []
p3p = []
p4p = []

players_position = [p1p,p2p,p3p,p4p]
winner = None

reachedEnd = False
def get_random_dice_number():
    return random.randint(1,6)

def get_snake_ladder_grid(grid_size):
    return grid_size*grid_size

def update_player_position(gs,player,diceNumber):

    print("Player dice number is %s", diceNumber)
    print("player %s", player+1)
    
    for pp in range(len(players_position)):
        if player == pp:
            players_position[pp].append(diceNumber)
    
        

    if players[player] + diceNumber > gs:
        return
    else:
        players[player] = players[player] + diceNumber

    print("player of player %s", players[player])
    if players[player] == gs:
        reachedEnd = True
        winner = player+1

grid_size = input("Enter the grid size")
gs = get_snake_ladder_grid(int(grid_size))

while not reachedEnd:
    for player in range(len(players)):
        print("The current player is %s",player+1)

        diceNumber = get_random_dice_number()
        update_player_position(gs,player,diceNumber)
    

print("The Winner is %s",winner)
print("The current postions")
print("Player 1 - %s",players_position[1])
print("Player 2 - %s",p2p)
print("Player 3 - %s",p3p)
print("Player 4 - %s",p4p)
