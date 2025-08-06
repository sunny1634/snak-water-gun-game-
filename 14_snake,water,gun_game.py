import random
'''
1 for snake 
0 for  gun
-1 for water
'''
computer=random.choice([1,0,-1])
youstr=input("enter your choice:")
youDict={"s":1,"g":0,"w":-1}
reverseDict={1:"snake",0:"gun",-1:"water"}
you= youDict[youstr]

print(f"your choice  is {reverseDict[you]}\ncomputer choice is {reverseDict[computer]} ")

if(computer==you):
    print("it's a draw")
else:
    if(computer==1 and you==0):
        print("you win")
    elif(computer==1 and you==-1):
        print("computer wins")
    elif(computer==0 and you==1):
        print("computer wins")
    elif(computer==0 and you==-1):
        print("you wins")
    elif(computer==-1 and you==0):
        print("computer wins")
    elif(computer==-1 and you==1):
        print("you wins")
    else:
        print("something  went wrong!")

