#!/usr/bin/env python3

import pexpect
import getpass

host = input("Enter Raspberry Pi IP: ")
user = input("Enter username: ")
password = getpass.getpass("Enter password: ")

ssh_command = f"ssh {user}@{host}"

child = pexpect.spawn(ssh_command, encoding='utf-8', timeout=20)

index = child.expect([
    "Are you sure you want to continue connecting",
    "[Pp]assword:"
])

if index == 0:
    child.sendline("yes")
    child.expect("[Pp]assword:")

child.sendline(password)

# Wait until shell prompt appears
child.expect(r"\$|#")

print("Connected successfully!")

# Switch to interactive mode
child.interact()
