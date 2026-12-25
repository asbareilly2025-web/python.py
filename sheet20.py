correct = "python123"
attempts = 0
while True:
    pwd = input("Enter password: ")
    if pwd == correct:
        print("Access granted")
        break
    attempts += 1
    if attempts > 3:
        print("Too many incorrect attempts. Stopped.")
        break
    print("Incorrect password")