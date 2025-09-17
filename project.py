import os
import shutil
import socket
import datetime

# ---------------------- Utility Functions ----------------------

# List all files in the current directory
def list_files():
    for f in os.listdir():
        if os.path.isfile(f):
            print(f)
# List all directories in the current directory
def list_dirs():
    for f in os.listdir():
        if os.path.isdir(f):
            print(f)
# Show current date in "dd-mon-yyyy" format
def show_date():
    print(datetime.datetime.now().strftime("%d-%b-%Y").lower())
# Show current time in different formats
def show_time(option=None):
    now = datetime.datetime.now()
    if option == "-hours":
        print(now.strftime("%H"))   # Hours only
    elif option == "-mins":
        print(now.strftime("%M"))   # Minutes only
    elif option == "-secs":
        print(now.strftime("%S"))   # Seconds only
    else:
        print(now.strftime("%H:%M:%S"))  # Full time
# Display the contents of a file (like `cat` in Linux)
def cat_file(filename):
    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found.")
# Show first N lines of a file (like `head`)
def head_file(n, filename):
    try:
        with open(filename, "r") as f:
            for i, line in enumerate(f):
                if i >= n:
                    break
                print(line, end="")
    except FileNotFoundError:
        print("File not found.")
# Show last N lines of a file (like `tail`)
def tail_file(n, filename):
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            for line in lines[-n:]:
                print(line, end="")
    except FileNotFoundError:
        print("File not found.")
# Copy a file from source to destination
def copy_file(src, dest):
    try:
        shutil.copy(src, dest)
        print(f"Copied {src} to {dest}")
    except FileNotFoundError:
        print("Source file not found.")
# Remove a file
def remove_file(filename):
    try:
        os.remove(filename)
        print(f"{filename} removed.")
    except FileNotFoundError:
        print("File not found.")
# Empty a file (make it 0 bytes without deleting it)
def empty_file(filename):
    try:
        open(filename, "w").close()
        print(f"{filename} emptied.")
    except Exception as e:
        print(f"Error: {e}")
# Show the system's IP address (like `ipconfig` in Windows)
def ipconfig():
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
        print(f"IP Address: {ip_address}")
    except Exception as e:
        print(f"Error: {e}")
# Show the present working directory (like `pwd` in Linux)
def pwd():
    print(os.getcwd())
# Clear the terminal screen (works for both Windows & Linux)
def clear():
    os.system("cls" if os.name == "nt" else "clear")
# ---------------------- Shell Implementation ----------------------
def shell():
    """
    Custom shell loop.
    Accepts commands from user and executes corresponding functions.
    """
    while True:
        try:
            # Take input and split into tokens
            cmd = input("myShell> ").strip().split()
            if not cmd:
                continue
            # Match commands with their functions
            if cmd[0] == "list":
                list_files()
            elif cmd[0] == "dirs":
                list_dirs()
            elif cmd[0] == "date":
                show_date()
            elif cmd[0] == "time":
                if len(cmd) > 1:
                    show_time(cmd[1])
                else:
                    show_time()
            elif cmd[0] == "cat":
                if len(cmd) > 1:
                    cat_file(cmd[1])
                else:
                    print("Usage: cat <filename>")
            elif cmd[0] == "head":
                if len(cmd) > 2 and cmd[1].startswith("-"):
                    n = int(cmd[1][1:])  # e.g., "-5" → 5
                    head_file(n, cmd[2])
                else:
                    print("Usage: head -<n> <filename>")
            elif cmd[0] == "tail":
                if len(cmd) > 2 and cmd[1].startswith("-"):
                    n = int(cmd[1][1:])  # e.g., "-5" → 5
                    tail_file(n, cmd[2])
                else:
                    print("Usage: tail -<n> <filename>")
            elif cmd[0] == "copy_file":
                if len(cmd) > 2:
                    copy_file(cmd[1], cmd[2])
                else:
                    print("Usage: copy_file <src> <dest>")
            elif cmd[0] == "remove_file":
                if len(cmd) > 1:
                    remove_file(cmd[1])
                else:
                    print("Usage: remove_file <filename>")
            elif cmd[0] == "empty_file":
                if len(cmd) > 1:
                    empty_file(cmd[1])
                else:
                    print("Usage: empty_file <filename>")
            elif cmd[0] == "ipconfig":
                ipconfig()
            elif cmd[0] == "pwd":
                pwd()
            elif cmd[0] == "clear":
                clear()
            elif cmd[0] == "exit":
                break
            else:
                print("Invalid command!")  # Unknown command
        except Exception as e:
            print(f"Error: {e}")
# ---------------------- Run Shell ----------------------
if __name__ == "__main__":
    shell()
