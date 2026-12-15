
import hashlib

def generate_hash(text, algorithm):
    data = text.encode()

    if algorithm == "SHA-256":
        result = hashlib.sha256(data).hexdigest()
    elif algorithm == "SHA-512":
        result = hashlib.sha512(data).hexdigest()
    else:
        print("Invalid algorithm!")
        return

    return result


print("================================")
print("   CRYPTOGRAPHIC HASHING TOOL")
print("================================")

message = input("Enter text to hash: ")

print("\nChoose Hash Algorithm:")
print("1. SHA-256")
print("2. SHA-512")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    algorithm = "SHA-256"
elif choice == "2":
    algorithm = "SHA-512"
else:
    algorithm = "Invalid"

hash_value = generate_hash(message, algorithm)

if hash_value:
    print("\nOriginal Text:", message)
    print("Algorithm:", algorithm)
    print("Generated Hash:", hash_value)
    print("\nHash generated successfully!")
  
