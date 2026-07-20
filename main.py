failed_logins = 0
failed_users = {}
failed_ips = {}

with open("security.log", "r") as file:
    for line in file:
        if "Login failed" in line:
            failed_logins += 1
            parts = line.split()
            username = parts [6]
            ip = parts[8]
            time_stamps = parts[1]

            if username not in failed_users:
                failed_users[username] = 1
            else:
                failed_users[username] += 1

            if ip not in failed_ips:
                failed_ips[ip] = 1
            else:
                failed_ips[ip] += 1

print(f"Total failed logins = {failed_logins}\n ")
print(f"Total failed users = {failed_users}\n ")
print(f"Total failed ips = {failed_ips} " )
