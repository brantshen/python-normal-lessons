import hashlib

def hash_my_details():
    username = input('Enter Username \n')
    password = input('Enter password \n')
    digest = hashlib.sha1(password.encode()).hexdigest()
    return f'Welcome user {username} and with \n password {digest}'

print(hash_my_details())