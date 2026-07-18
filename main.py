with open("security.log", "r") as file:
    for line in file:
        if "Login failed" in line:
            print(line)
