base = ["12345", "12346", "12347"] #list 

pass_user = input("Enter a password for the user")

for item in base:
 if i == pass_user:
 print('You are correct')
 else:
    print('You are incorrect') 







base = ["12345", "12346", "12347"]

pass_user = input("Enter a password for the user")

while True:
  pass_user = input("Enter a password for the user")
  for item in base:
    if pass_user == item:
     print("Пароль верен. Приветствуем!")
  else:
     print(f"Введенный пароль {pass_user} Не верен!")
     break

