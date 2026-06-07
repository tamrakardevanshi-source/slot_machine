import random
MAX_LINES=3
MAX_BET=100
ROWS=3
COLS=3
symbol_frequency={
  "A":5,
  "B":3,
  "C":4,
  "D":6
}
symbol_value={
  "A":20,
  "B":30,
  "C":40,
  "D":10
}
def slot_machine_spin():
    symbol_grid=[[None for _ in range(COLS)] for _ in range(ROWS)]
    # this built the symbol grid like this ->
    # [
#   [None, None, None],
#   [None, None, None],
#   [None, None, None]
#    ]
    random_list=[]
    for item , freq in symbol_frequency.items():
      for i in range (freq):
       random_list.append(item)
        
    random.shuffle(random_list)
    
    
    index=0
    for j in  range (ROWS):
      for k in range (COLS):
        symbol_grid[j][k]=random_list[index]
        index+=1
    return symbol_grid     

def check_winnng(lines,grids,bet):
  winning_amount=0
  grid = grids  
  for i in range (lines):
    check=grid[i][0]
    win=1
    for j in range (COLS):
     if grid[i][j]!=check:
       win=0
    if win==1:
      
      winning_amount+=symbol_value[check]*bet
      print(f"congrats you won ${winning_amount}")
      return winning_amount
      break
  return 0  


def get_bet(balance,lines):
  while True:
    bet =input("how much do you wnna bet on each line ?: $ ")
    if bet.isdigit():
     bet=int(bet)
     line=lines
     total_bet=line*bet
     if(total_bet<=balance):
       break
     else:
       print("you dont have enough balance  ?")
    else:
      print("put the real number you dumbass") 
  return bet    
     
def get_lines():
  while True:
    line =input("how many lines yo wnna choose between (1-"+ str(MAX_LINES)+")")
    if line.isdigit():
     line=int(line)
     if(1<=line<=MAX_LINES):
       break
     else:
       print("are you blind or something ? it should be between (1-"+ str(MAX_LINES)+")")
    else:

       print("take  the valid line you asshole") 
  return line     
      
def deposite():
  while True:
    amount=input("what do you wanna deposite??: $")
    if amount.isdigit():
     amount=int(amount)
     if(amount>0):
       break
     else:
       print("if you don't have any money why the hell you are here ?")
    else:

       print("put the real number you dumbass") 
  return amount    
def print_grid(grids):
     for row in grids:
       print(" | ".join(row))
def main():
  balance=deposite()
  while True:
   print(f"balance: {balance}")
   choice=input("press q if you wnatt to quit")
   if choice=="q":
     break
   lines=get_lines()
   bet=get_bet(balance,lines)
   grids=slot_machine_spin()
   print_grid(grids)
   moneyy=check_winnng(lines,grids,bet)
   total_bet=bet*lines
   balance+=moneyy-total_bet
   print(f"you won: ${moneyy}")
 
main()  