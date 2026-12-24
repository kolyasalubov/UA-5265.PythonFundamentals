import string

lowercase_str = string.ascii_lowercase
uppercase_str = string.ascii_uppercase
digits_str = string.digits
symbols = "#$@"
min_len = 6
max_len = 16

def check_valid(password):
    return(
        min_len<=len(password)<=max_len and
        any(char in lowercase_str for char in password) and
        any(char in uppercase_str for char in password) and
        any(char in digits_str for char in password) and
        any(char in symbols for char in password)

    )

user_password = input("Enter your password: ")
if check_valid(user_password):
    print("Password is valid.")
else:
    print("Password is invalid.")
        