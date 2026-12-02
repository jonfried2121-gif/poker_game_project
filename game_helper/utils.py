import random
from game_helper.computer_handler import computer_operator
from game_helper.rankings import sort_hand,get_rank,flush,full_house,four_of_a_kind,three_of_a_kind,two_of_a_kind,two_of_two
from game_helper.tie_breaker import flush_winner,two_zoog_winner,zoog_winner,bigger_card_winner
def create_deck():
    deck =[]
    for shape in "HDSL":
        for val in range(2,15):
            deck.append((val,shape))
    return deck

def shuffle(deck:list):
    for i in range(1000):
        index = random.randint(0,51)
        card = deck.pop(index)
        put = random.randint(0,50)
        deck.insert(put,card)
    return

def hand_deck(deck):
    hand = []
    for i in range(5):
        hand.append(deck.pop())
    return hand


def user_replace(deck:list[tuple],hand:list[tuple],pick:list)->list[tuple]:
    for p in pick:
        card =hand.pop(int(p)-1)
        hand.insert(int(p)-1,deck.pop())
    return hand

def computer_hand(deck)->list[tuple]:
    c_hand = hand_deck(deck)
    c_hand = sort_hand(c_hand)
    index = computer_operator(c_hand)
    if index:
        c_hand = user_replace(deck,c_hand,index)
    return c_hand,len(index)


def get_winner(computer_hand:list[tuple],player_hand:list[tuple]):
    options= {8 :four_of_a_kind(player_hand) > four_of_a_kind(computer_hand),

    7: full_house(player_hand) > full_house(computer_hand),

    6 : flush_winner(computer_hand,player_hand),

    4:three_of_a_kind(player_hand) > three_of_a_kind(computer_hand),3 :two_zoog_winner(computer_hand,player_hand),

    2: zoog_winner(computer_hand,player_hand),1 : bigger_card_winner(computer_hand,player_hand)}

    rank_computer = get_rank(computer_hand)
    rank_player = get_rank(player_hand)
    
    if rank_computer > rank_player:
        return "Computer"
    if rank_player > rank_computer:
        return "player"
    
    else:
        if options[rank_player]:
            return "player"
        return "Computer"

def update_score(who,winner):
    if who == winner:
        return 1
    return 0

def totai_winner(player,computer):
    if player > computer:
        print("player is the game winner !!!")
    elif computer > player:
        print("Computer is the game winner !!!")
    else:
        print("It is a Draw!!!")

def end_game(computer,player):
    if player == 6 or computer == 6:
        return True
    return

def return_cards(deck,player,computer):
    for i in range(len(player)):
        deck.append(player[i])
        deck.append(computer[i])
    print(len(deck))
    return