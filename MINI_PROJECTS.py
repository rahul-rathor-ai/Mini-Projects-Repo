'snake , water ,gun game 🐍💧🔫 '
# import random
# print("'snake','water','gun' game ")
# while True:
#     x=input("want to stop? type: 'stop'")
#     if(x=='stop'):
#         
#     else:
#             computer = random.choice(["snake", "water", "gun"])
#             guess=input("select any of the following :'snake','water','gun' game " )

#             # Check invalid input
#             if guess not in ["snake", "water", "gun"]:
#              print("Invalid choice! Try again.")
#              continue

#          # game logic
#             print("Computer chose:", computer)
#             if(guess==computer):
#                 print("draw")
#             elif(guess=='snake' and computer=='water'):
#                 print("you win")
#             elif(guess=='snake' and computer=='gun'):
#                 print("you lose ! try again")
#             elif(guess=='water' and computer=='snake'):
#                 print("you lose ! try again")
#             elif(guess=='water' and computer=='gun'):
#                 print("you win")
#             elif(guess=='gun' and computer=='snake'):
#                 print("you win")
#             elif(guess=='gun' and computer=='water'):
#                 print("you lose ! try again")
                
    
' number: " guessing game "😜'
# import random
# secret_num = random.randint(1, 20)//6
# attempts = 0
# print("🎯 Number Guessing Game")
# print("I have chosen a number: between 1 and 20.")

# while True:

#     guess = int(input("Enter your guess: "))
#     attempts += 1

#     if guess < secret_num:
#      print("Too low! Try again.")

#     elif guess > secret_num:
#      print("Too high! Try again.")

#     else:
#      print("Correct! 🎉")
#      print("You found the number: in", attempts, "attempts.")
     

"PYTHON BANKING SYSTEM USING FUNCTIONS"
# print("           ==========WELCOME TO PYTHON BANKING SYSTEM===============         ")
# balance=10000
# name=input("enter your name : ")
# acc_no=123
# print(f"welcome {name} in my PYTHON BANKING SYSTEM ")

# def check_balance():
#     print(f"your current balance : {balance}")
#     print("thank for your interaction! ")
    
# def deposit():
#    global balance 
#    amount = float(input("Enter deposit amount: Rs. "))
#    if amount > 0:
#         balance += amount
#         print("Amount deposited successfully!")
#         print("Updated Balance: Rs.", balance)

#    else:
#        print("Invalid deposit amount!")
    
    
# def withdraw():
#    global balance
#    amount = float(input("Enter withdrawal amount: Rs. "))
#    if amount <= 0:
#        print("Invalid withdrawal amount!")
#    elif amount <= balance:
#         balance -= amount
#         print("Please collect your cash.")
#         print("Updated Balance: Rs.", balance)
#    else:
#        print("Insufficient Balance!")
# def info():
#      print(f"Account holder name : {name}")
#      print(f"account id {acc_no}")
#      print(f"current balnce: {balance}")

# def update(new_name,new_acc_no):
#     global name,acc_no
#     name=new_name
#     acc_no=new_acc_no
    
# while True:
#     end=input("Do you want to exit (yes/no): ").strip().lower()
#     if end=="yes":
#             print(f'thank you {name} to visit our service ') 
#             feedback=(input("enter your feedback please !"))  
#             print("thank you for feedback")
#             break
#     else:
#         print('''
#                 1- To Check Your Current Balance 
#                 2- To Deposit Money
#                 3- TO Withdraw Money 
#                 4- Account info
#                 5- for account update
#                 ''')
#         num=int(input('select your task you want to preform (Eg-select number b/w 1 TO 4): '))
#         if num ==1:
#             check_balance()

#         elif num==2:
#          deposit()
            
#         elif num==3:
#             withdraw()

#         elif num==4:
#              info()
            
#         elif num==5:
#              x=input("enter new name : ")
#              y=int(input("enter new new_acc_no : "))
#              update(x,y)


'MINI CHAT SYSTEM CODE OF PYTHON USING OOPS'
# print("============== Mini Chat System ================")
# class users:
#     list_of_user = []

#     def __init__(self, user_name):
#         self.user_name = user_name

#         if user_name not in users.list_of_user:
#             users.list_of_user.append(user_name)
#         else:
#             print("User already registered!")


# class message:
#     def __init__(self, sender, content):
#         self.sender = sender
#         self.content = content

#     def display(self):
#         print(f"{self.sender}: {self.content}")


# class chatroom:
#     room_name = "python chatroom"
#     room_count = 0

#     def __init__(self):
#         self.chatroom_user = []
#         self.chatroom_chat = []
#         self.chat_history = {}

#         chatroom.room_count += 1

#         print(f"{chatroom.room_name} created")

#     def join_room(self, user_name):

#         if user_name not in users.list_of_user:
#             print("Unknown user!")
#             return

#         if user_name in self.chatroom_user:
#             print("User already in chatroom!")
#             return

#         self.chatroom_user.append(user_name)

#         self.chat_history[user_name] = []

#         print(f"{user_name} joined {chatroom.room_name}")

#     def leave_room(self, user_name):

#         if user_name in self.chatroom_user:
#             self.chatroom_user.remove(user_name)

#             print(f"{user_name} exited {chatroom.room_name}")

#         else:
#             print("User is not in chatroom!")

#     def send_message(self, sender, content):

#         if sender not in self.chatroom_user:
#             print("Unknown user or user not in chatroom!")
#             return

#         msg = message(sender, content)

#         self.chatroom_chat.append(msg)

#         self.chat_history[sender].append(msg)

#         msg.display()

#     def view_history(self, user_name):

#         if user_name not in self.chat_history:
#             print("No chat history found!")
#             return

#         print(f"----- {user_name}'s Chat History -----")

#         for msg in self.chat_history[user_name]:
#             msg.display()

#     def chat_info(self):

#         print(f"\nUsers in {chatroom.room_name}:")
#         print(f"Total users: {len(self.chatroom_user)}")

#         for user in self.chatroom_user:
#             print(user)

#         print("\nAll Messages:")

#         for msg in self.chatroom_chat:
#             msg.display()

#     @classmethod
#     def room_info(cls):
#         print(f"Total rooms created: {cls.room_count}")


# # Creating users
# u1 = users("Rahul")
# u2 = users("Aman")
# u3 = users("Rohit")
# # Creating chatroom

# c1 = chatroom()
# # Joining chatroom

# c1.join_room("Rahul")
# c1.join_room("Aman")
# c1.join_room("Rohit")
# # Sending messages

# c1.send_message("Rahul", "Hello everyone!")
# c1.send_message("Aman", "Hi Rahul!")
# c1.send_message("Rohit", "How are you guys?")
# # Viewing individual history

# c1.view_history("Rahul")
# c1.view_history("Aman")
# # Chatroom information

# c1.chat_info()
# # Leaving chatroom
# c1.leave_room("Rohit")
# # Class method
# chatroom.room_info()


