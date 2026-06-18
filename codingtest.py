print("welcome to number guessing, you have 5 chances to answer the correct number chosen")
print("i have picked a number between 1-50 now itd your time to try and guess it")
secret_number = 27
chances_left = 5
while chances_left == 5:
    guess=int(input("enter your first number 1-50"))
    chances_left-=1

    if guess == secret_number:
        print("congratualtions you win")
        print("the loop has stopped")
    elif guess - secret_number <=3:
        print("HOT")
    elif guess - secret_number <=8:
        print("WARM")
    elif guess - secret_number <=13:
        print("COLD")
    else:
        print("ICE COLD")


while chances_left == 4:
    guess=int(input("enter your second number 1-50"))
    chances_left-=1

    if guess == secret_number:
        print("congratualtions you win")
        print("the loop has stopped")
    elif guess - secret_number <=3:
        print("HOT")
    elif guess - secret_number <=8:
        print("WARM")
    elif guess - secret_number <=13:
        print("COLD")
    else:
        print("ICE COLD")


while chances_left == 3:
    guess=int(input("enter your third number 1-50"))
    chances_left-=1

    if guess == secret_number:
        print("congratualtions you win")
        print("the loop has stopped")
    elif guess - secret_number <=3:
        print("HOT")
    elif guess - secret_number <=8:
        print("WARM")
    elif guess - secret_number <=13:
        print("COLD")
    else:
        print("ICE COLD")

while chances_left == 2:
    guess=int(input("enter your fourth number 1-50"))
    chances_left-=1

    if guess == secret_number:
        print("congratualtions you win")
        print("the loop has stopped")
    elif guess - secret_number <=3:
        print("HOT")
    elif guess - secret_number <=8:
        print("WARM")
    elif guess - secret_number <=13:
        print("COLD")
    else:
        print("ICE COLD")


while chances_left == 1:
    guess=int(input("enter your fifth number 1-50"))
    chances_left-=1

    if guess == secret_number:
        print("congratualtions you win")
        print("the loop has stopped")
    elif guess - secret_number <=3:
        print("HOT")
    elif guess - secret_number <=8:
        print("WARM")
    elif guess - secret_number <=13:
        print("COLD")
    else:
        print("ICE COLD") 

if guess==secret_number:
    print("victory")
else:
    print("game over")