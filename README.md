# Crypto Assignment App

## Description

This project is a simple Python command-line application that demonstrates basic cryptography concepts. The app can generate SHA-256 hashes for input strings or files, encrypt and decrypt text using a Caesar cipher, and optionally simulate a digital signature using OpenSSL.

## Features

1. Generate a SHA-256 hash from a text string.
2. Generate a SHA-256 hash from a file.
3. Encrypt text using a Caesar cipher.
4. Decrypt Caesar cipher text using the same shift value.
5. Extra credit: Use OpenSSL to generate an RSA key pair, sign a message, and verify the digital signature.

## Files

- `crypto_app.py` contains the main Python program.
- `README.md` explains the project and how it works.
- `sample.txt` is a small test file that can be used for SHA-256 file hashing.

## How to Run

Make sure Python is installed on your computer. Then open a terminal in the project folder and run:

```bash
python crypto_app.py
```

On some systems, you may need to use:

```bash
python3 crypto_app.py
```

## OpenSSL Extra Credit

The OpenSSL digital signature option requires OpenSSL to be installed. If OpenSSL is installed, the program will create a private key, create a public key, sign a message file, and verify the signature.

The program uses SHA-256 with RSA for the digital signature example.

## GitHub Submission

To submit this project, upload these files to a GitHub repository:

- `crypto_app.py`
- `README.md`
- `sample.txt`

Then copy the GitHub repository link and submit it with the assignment.
