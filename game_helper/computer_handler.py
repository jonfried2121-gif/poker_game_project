from game_helper.rankings import flush,sort_hand

def index_no_two_three(hand:list[tuple])-> list:
    before = False
    out = []   
    for i in range(1,len(hand)):
        if len(out) == 3:
            return out
        if hand[i-1][0] != hand[i][0]:
            if not before:
                out.append(i)
            if before:
                before = False
        else:
            before = True
    if hand[3][0] != hand[4][0]:
        out.append(4)
    return out

def computer_operator(hand:list[tuple])->list[tuple]:
    if flush(hand):
        return
    index = index_no_two_three(hand)
    if index == []:
        return
    return index

    




            
