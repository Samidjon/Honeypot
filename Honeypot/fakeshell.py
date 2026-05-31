import socket

current_dir = "/root"

filesystem = {
    "/root": [
        "documents",
        "downloads",
        "backup.zip"
    ],

    "/root/documents": [
        "passwords.txt",
        "notes.txt"
    ],

    "/root/downloads": [
        "ubuntu.iso"
    ]
}

files = {
    "passwords.txt": "admin:123456\nroot:qwerty",

    "notes.txt": "Buy new server tomorrow"
}


def execute_command(command):
    global current_dir

    command = command.strip()

    if command == "pwd":
        return current_dir

    elif command == "ls":

        if current_dir in filesystem:
            return " ".join(filesystem[current_dir])

        return ""

    elif command.startswith("cd "):

        folder = command[3:].strip()

        new_path = f"{current_dir}/{folder}"

        if new_path in filesystem:
            current_dir = new_path
            return ""

        return "No such directory"

    elif command.startswith("cat "):

        filename = command[4:].strip()

        if filename in files:
            return files[filename]

        return "File not found"

    elif command == "whoami":
        return "root"

    elif command == "uname -a":
        return "Linux ubuntu 5.15.0-generic x86_64"

    elif command == "help":
        return "ls pwd cd cat whoami uname -a exit"

    return f"{command}: command not found"


def get_prompt():
    return f"root@ubuntu:{current_dir}# "






