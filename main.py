import hashlib
import os

def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def monitor_file(filename):

    if not os.path.exists(filename):
        print("File not found!")
        return

    current_hash = calculate_hash(filename)

    if os.path.exists("file_hash.txt"):

        with open("file_hash.txt", "r") as hash_file:
            saved_hash = hash_file.read().strip()

        print("\n===== FILE INTEGRITY CHECK =====")

        if current_hash == saved_hash:
            print("STATUS: SAFE")
            print("No changes detected in the file.")

        else:
            print("WARNING: FILE MODIFIED!")
            print("The file content has changed.")

    else:
        with open("file_hash.txt", "w") as hash_file:
            hash_file.write(current_hash)

        print("Baseline hash created successfully!")
        print("Your file is now being monitored.")


if __name__ == "__main__":

    print("===== FILE INTEGRITY MONITOR =====")

    filename = input("Enter file name to monitor: ")

    monitor_file(filename)