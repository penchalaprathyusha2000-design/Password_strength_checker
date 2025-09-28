
#lenghth  > 8 char,digit ,uppercase, lowercase, special char
import re
def password_strngth_checker(password):
    if len(password) < 8:
        return "weak:passwrd must contain atleast 8 characters"
    if not any(char.isdigit() for char in password):
        return "weak:passwrd must contain atleast one digit"
    if not any(char.isupper() for char  in password):
        return "weak:password must contain atleast one uppercase"
    if not any(char.islower() for char  in password):
        return "weak:password must contain atleast one lowercase"
    if not re.search(r'[!@#$%^&*({})]',password):
        return "weak: password must contain atleast one special character"
    return 'strong:your password is secured.'

def check():
    print("create your password")
    while True:
        password=input("enter ur password or type 'exit' to 'quite:'")
        if password.lower()=='exit':
            print('thank you')
            break
        result=(password_strngth_checker(password))
        print(result)
        
check()
