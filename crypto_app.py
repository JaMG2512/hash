import hashlib
import subprocess
from pathlib import Path


def sha256_string(text: str) -> str:
    """Generate a SHA-256 hash from a text string."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(file_path: str) -> str:
    """Generate a SHA-256 hash from a file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("File not found.")

    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt text using a Caesar cipher."""
    result = ""

    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt text encrypted with a Caesar cipher."""
    return caesar_encrypt(text, -shift)


def run_openssl_signature_demo() -> None:
    """
    Optional extra credit:
    Uses OpenSSL to generate a private key, public key, sign a file, and verify the signature.
    OpenSSL must be installed on the computer for this to work.
    """
    message_file = Path("message.txt")
    private_key = Path("private_key.pem")
    public_key = Path("public_key.pem")
    signature_file = Path("signature.bin")

    message_file.write_text("This is a test message for digital signature verification.", encoding="utf-8")

    commands = [
        ["openssl", "genpkey", "-algorithm", "RSA", "-out", str(private_key), "-pkeyopt", "rsa_keygen_bits:2048"],
        ["openssl", "rsa", "-pubout", "-in", str(private_key), "-out", str(public_key)],
        ["openssl", "dgst", "-sha256", "-sign", str(private_key), "-out", str(signature_file), str(message_file)],
        ["openssl", "dgst", "-sha256", "-verify", str(public_key), "-signature", str(signature_file), str(message_file)],
    ]

    try:
        for command in commands:
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            if result.stdout:
                print(result.stdout.strip())

        print("Digital signature demo completed successfully.")

    except FileNotFoundError:
        print("OpenSSL was not found. Install OpenSSL to run this extra credit feature.")
    except subprocess.CalledProcessError as error:
        print("OpenSSL command failed:")
        print(error.stderr)


def main() -> None:
    while True:
        print("\nCrypto Assignment App")
        print("1. Generate SHA-256 hash from text")
        print("2. Generate SHA-256 hash from file")
        print("3. Encrypt text using Caesar cipher")
        print("4. Decrypt text using Caesar cipher")
        print("5. Extra Credit: OpenSSL digital signature demo")
        print("6. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                text = input("Enter text: ")
                print("SHA-256 hash:")
                print(sha256_string(text))

            elif choice == "2":
                file_path = input("Enter file path: ")
                print("SHA-256 hash:")
                print(sha256_file(file_path))

            elif choice == "3":
                text = input("Enter text to encrypt: ")
                shift = int(input("Enter shift number: "))
                print("Encrypted text:")
                print(caesar_encrypt(text, shift))

            elif choice == "4":
                text = input("Enter text to decrypt: ")
                shift = int(input("Enter shift number: "))
                print("Decrypted text:")
                print(caesar_decrypt(text, shift))

            elif choice == "5":
                run_openssl_signature_demo()

            elif choice == "6":
                print("Goodbye.")
                break

            else:
                print("Invalid option. Please try again.")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
