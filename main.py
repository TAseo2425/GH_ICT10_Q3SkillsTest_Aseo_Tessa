from pyscript import display, document

def account_creation(t):
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('username').value
    character = len(username)
    password = document.getElementById('password').value
    password_character = len(password)

    if character < 7:
        display(f'Username must have seven or more characters.', target='output')
    elif character >= 7: 
        if password_character < 10:
            display(f'Password must have atleast 10 letters.', target='output')
        elif password_character >= 10:
            if not password.isalpha():
                if password.isdigit():
                    display(f'Password must have letters and numbers.', target='output')
                else:
                    display(f'Account created. You may now log in using those credentials.', target='output')
            else:
                display(f'Password must have atleast one number.', target='output')
        

