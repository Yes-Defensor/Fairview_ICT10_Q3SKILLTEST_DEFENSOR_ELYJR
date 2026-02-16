from pyscript import document, display


users = {}
#defines the password to check if it has lower, upper, number and atleast 6 or more letters to it
def valid_password(lname):
    has_lower = any(c.islower() for c in lname)
    has_upper = any(c.isupper() for c in lname)
    has_digit = any(c.isdigit() for c in lname)
    long_enough = len(lname) >= 6
    return has_lower and has_upper and has_digit and long_enough

#defines username to check if it atleast or have more than 7 letters
def valid_username(name):
    long_enough = len(name) >= 7
    return long_enough

   
# gets first name and last name values
def Signup(e):
    first_name = document.getElementById("name").value
    last_name = document.getElementById("lname").value
#conditonals if valid_username is true then it proceeds to password otherwise ❌
    if valid_username(first_name):
        if valid_password(last_name):
            last_name = last_name
            message = f"User: {first_name}\nPassword: {last_name}\n Account created!"
        else:
            message = "❌Password must be at least 6 characters, include uppercase, lowercase, and a number."
    else:
        message = "❌Username too short must atleast be 7 Characters"

    document.getElementById("output").innerText = message


