import sys
sys.path.append('.')

print("Hello world")

welcome_string = "Welcome to the python application!"
print(welcome_string)

while True:
    user_input = input("User: ")
    if user_input.lower() in ['exit', 'quit', 'bye']:
        print("Exiting the application. Goodbye!")
        break

    

    print(f"Echo: {user_input}")