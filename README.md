# Secure-Archive-Vault

## Project Overview
A specialized Python-based encryption tool developed to secure sensitive technical documents, including architectural blueprints and engineering reports. This project focuses on implementing data-at-rest protection through cryptographic standards.

## Key Features
*   **Symmetric Encryption**: Utilizes the Fernet (AES-128 in CBC mode) standard for high-security file locking.
*   **Key Management**: Automated secure key generation and local storage protocols.
*   **Targeted Protection**: Specifically designed for securing `.pdf`, `.dwg`, and `.txt` files within technical archives.

## Technical Stack
*   **Language**: Python
*   **Cryptography Library**: `cryptography`
*   **Development environment**: GitHub-based version control for cybersecurity portfolio building.

## Current Files
*   `encryptor.py`: Core script for key generation and file encryption.
*   `.gitignore`: Prevents sensitive `.key` files from being accidentally uploaded to the public repository.

## Future Roadmap
*   Implementation of an automated security audit log.
*   Support for multi-file batch encryption.
