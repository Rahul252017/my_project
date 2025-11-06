import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
user_choice=input('What do you choose\n'
      '1: Rock\n'
      '2. Paper\n'
      '3. Scissors\n')
print(user_choice)
if user_choice=='1':
    print(f"Your Choice\n {rock}")
elif user_choice=='2':
    print("Your Choice\n"+paper)
elif user_choice=='3':
    print("Your Choice\n"+scissors)

my_choice = random.randint(1,3)

print(f"my choice {my_choice}")

if my_choice==1:
    print("My Choice\n" +rock)
elif    my_choice==2:
    print("My Choice\n"+paper)
elif my_choice==3:
    print("My Choice\n"+scissors)

if int(user_choice) == my_choice:
    print("All good, we both are same")
elif (user_choice =='1' and my_choice ==2) or (user_choice=='2' and my_choice==3) or (user_choice=='3' and my_choice==1):
    print("OOHHOO I win")
else:
    print("You win")


