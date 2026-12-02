
def show_hand(who,hand:list[tuple]):
    if who == "player":
        print("Your hand: ",end="")
    else:
        print("computer hand: ",end="")

    for place,card in enumerate(hand):
        if 10 < card[0] :
            if card[0] == 11:
                print(f"[{place +1}] {"J"}:{card[1]}, ",end="")
            elif card[0] == 12:
                 print(f"[{place +1}] {"Q"}:{card[1]}, ",end="")
            elif card[0] == 13:
                 print(f"[{place +1}] {"K"}:{card[1]}, ",end="")
            else:
                print(f"[{place +1}] {"A"}:{card[1]}, ",end="")
        else:
            print(f"[{place +1}] {card[0]}:{card[1]}, ",end="")
    print()
            
def user_pick():
    if change():
        flag = True
        again = False
        while flag:
            answer = input("enter the number of the cards you want to replace: ")
            pick = answer.split()
            if len(pick) > 3:
                print("you can pick maximum 3 cards")
            for num in pick:
                if num not in "12345" or len(num) != 1:
                    again = True       
            if again:
                print("please enter valid numbers")
                continue
            flag = False
        return pick
    else:
        return 0

def change():
    flag = True
    while flag:
        a = input("do you want to replace cards (y/n): ")
        if a == "y":
            return True
        if a == "n":
            return
        continue
        
def show_replaced_cards(n_user,n_computer):
    print(f"Cards replaced: you {n_user}, computer {n_computer}.")

def winner_printer(winner):
    print(f"{winner} win the hand")

def score_printer(computer:int,player:int,winner):
    print (f"Score: You {player}  - Computer {computer}")
    