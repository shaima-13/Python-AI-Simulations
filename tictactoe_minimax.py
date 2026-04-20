def ConstBoard(board):
  print("\n\nCurrent State of Board : \n\n")
  for i in range(9):
    if (i%3==0 and i!=0):
      print("\n-----+-----+-----")
    if board[i]==0:
      print("   ",end="  ")
    elif board[i]==-1:
      print("  X",end="  ")
    else:
      print("  O",end="  ")
    if i%3!=2:
      print("|",end="")
  print("\n\n")


def BoardPos():
  print("\n\n")
  for i in range(9):
    if (i%3==0 and i!=0):
      print("\n-----+-----+-----")
    print(" ",i+1,end="  ")
    if i%3!=2:
      print("|",end="")
  print("\n\n")


def User1Turn(board):
  pos=int(input("\n\nEnter X's position [1-9] : "))
  if board[pos-1]!=0:
    print("\nWrong Move\n")
    exit(0)
  board[pos-1]=-1


def User2Turn(board):
  pos=int(input("\n\nEnter O's position [1-9] : "))
  if board[pos-1]!=0:
    print("\nWrong Move\n")
    exit(0)
  board[pos-1]=1


def minimax(board,player):
  x=analyseboard(board)
  if(x!=0):
    return x*player;
  pos=-1
  value=-2
  for i in range(9):
    if board[i]==0:
      board[i]=player;
      score=-minimax(board,player*-1)
      board[i]=0;
      if score>value:
        value=score;
        pos=i;
  if (pos==-1):
    return 0;
  else:
    return value;


def CompTurn(board):
  pos=-1
  value=-2
  for i in range(9):
    if board[i]==0:
      board[i]=1
      score=-minimax(board,-1)
      board[i]=0;
      if score>value:
        value=score;
        pos=i;
  board[pos]=1


def analyseboard(board):
  cb=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
  for i in cb:
    if (board[i[0]]==board[i[1]]) and (board[i[1]]==board[i[2]]) and (board[i[0]]!=0):
      if board[i[0]]==-1:
        return -1
        break
      else:
        return 1
        break
  return 0


def main():
  print("==RULES==\n\nPlayer 1 can play with 'X' and Player 2 with 'O'")
  print("If a player can mark 3 marks together either horizontally,vertically or diagonally they win")
  print("Each player will be asked to mark their symbol in a position on the board. The positions are:")
  BoardPos()
  print("If a player enter a position which is already occupied, the game automatically exits")
  print("\nThat's it! Have fun playing!\n\n")
  choice=int(input("Enter 1 for Single-Player or 2 for Multi-Player Game : "))
  board=[0,0,0,0,0,0,0,0,0]

  if choice==1:
    print("Computer: O vs. You: X")
    player=int(input("Enter to play 1(st) or 2(nd): "))
    for i in range(9):
      if (analyseboard(board)!=0):
        break
      if (i+player)%2==0:
        CompTurn(board)
      else:
        ConstBoard(board)
        User1Turn(board)

  else:
    for i in range(9):
      if(analyseboard(board)!=0):
        break
      if i%2==0:
        ConstBoard(board)
        User1Turn(board)
      else:
        ConstBoard(board)
        User2Turn(board)

  ConstBoard(board)
  if analyseboard(board)==0:
    print("\n\nDraw!\n\n")
  elif analyseboard(board)==-1:
    print("\n\nPlayer X Wins!!!\n\n")
  else:
    print("\n\nPlayer O Wins!!!\n\n")
