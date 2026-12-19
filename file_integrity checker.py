import hashlib
import json
import os


# File to store original hashes
HASH_DATABASE = "hash_database.json"


# Calculate SHA-256 hash of a file
def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:

            while True:
                data = file.read(4096)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("\nError: File not found.")
        return None

    except PermissionError:
        print("\nError: Permission denied.")
        return None


# Load saved hash database
def load_database():

    if os.path.exists(HASH_DATABASE):

        try:
            with open(HASH_DATABASE, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            print("\nError: Unable to read hash database.")
            return None

    return {}


# Save hash database
def save_database(database):

    with open(HASH_DATABASE, "w") as file:

        json.dump(database, file, indent=4)


# Register original file hash
def register_file():

    file_path = input("\nEnter file path: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("\nError: Invalid file path.")
        return

    file_hash = calculate_hash(file_path)

    if file_hash is None:
        return

    database = load_database()

    if database is None:
        return

    database[os.path.abspath(file_path)] = file_hash

    save_database(database)

    print("\nFile registered successfully!")
    print("File:", os.path.basename(file_path))
    print("SHA-256:", file_hash)


# Verify file integrity
def verify_file():

    file_path = input("\nEnter file path: ").strip().strip('"')

    absolute_path = os.path.abspath(file_path)

    if not os.path.isfile(absolute_path):
        print("\nError: File not found.")
        return

    database = load_database()

    if database is None:
        return

    if absolute_path not in database:
        print("\nError: File has not been registered.")
        return

    original_hash = database[absolute_path]

    current_hash = calculate_hash(absolute_path)

    if current_hash is None:
        return

    print("\nFile:", os.path.basename(file_path))
    print("Original Hash:", original_hash)
    print("Current Hash: ", current_hash)

    if original_hash == current_hash:

        print("\n[SAFE] File integrity verified.")
        print("No changes detected.")

    else:

        print("\n[WARNING] File integrity compromised!")
        print("File modification detected.")


# Display menu
def main():

    while True:

        print("\n===================================")
        print("       FILE INTEGRITY CHECKER")
        print("===================================")

        print("1. Register File")
        print("2. Verify File Integrity")
        print("3. Exit")

        choice = input("\nSelect an option (1-3): ")

        if choice == "1":

            register_file()

        elif choice == "2":

            verify_file()

        elif choice == "3":

            print("\nExiting File Integrity Checker.")
            break

        else:

            print("\nInvalid selection. Please try again.")


# Run application
if __name__ == "__main__":

    main()
