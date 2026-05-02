from cryptography.fernet import Fernet

def generate_key():
    """Generates a key and saves it to a file"""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved as 'secret.key'")

def encrypt_file(filename):
    """Encrypts a file using the generated key"""
    with open("secret.key", "rb") as key_file:
        key = key_file.read()
    
    f = Fernet(key)
    with open(filename, "rb") as file:
        file_data = file.read()
    
    encrypted_data = f.encrypt(file_data)
    with open(filename + ".locked", "wb") as file:
        file.write(encrypted_data)
    print(f"{filename} has been encrypted.")

if __name__ == "__main__":
    # In a real scenario, you'd run generate_key once
    print("Security Vault Tool Initialized")
