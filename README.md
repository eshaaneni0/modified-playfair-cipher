# Playfair-DK: Enhanced Dual-Key Playfair Cipher Encryption System

A Python-based cryptographic application that implements an enhanced version of the classical Playfair Cipher algorithm. The proposed Playfair-DK algorithm introduces a dual-key encryption mechanism, dynamic coordinate shifting, XOR-based encryption, and support for letters, numbers, and special characters to improve the security of traditional Playfair encryption.

---

##  Project Overview

The traditional Playfair Cipher is a classical digraph substitution cipher that encrypts pairs of characters. This project enhances the original algorithm by introducing:

- A 7×7 encryption matrix
- Dual-key architecture
- Coordinate shifting technique
- XOR-based secondary encryption
- Support for numbers and special characters
- Space preservation and restoration

These modifications increase the complexity of the ciphertext and improve resistance against classical cryptanalysis techniques.

---

##  Features

- 7×7 Dynamic Playfair Matrix
- Dual-Key Encryption System
- Coordinate Shift Mechanism
- Modified Playfair Substitution Rules
- XOR-Based Secondary Encryption
- Support for Alphabets, Numbers, and Symbols
- Automatic Padding Handling
- Space Preservation and Restoration
- Complete Encryption and Decryption Process

---

##  Security Enhancements

Compared to the traditional Playfair Cipher, the Playfair-DK algorithm introduces:

| Traditional Playfair | Playfair-DK |
|---------------------|-------------|
| 5×5 Matrix | 7×7 Matrix |
| Single Key | Dual Keys |
| Letters Only | Letters, Numbers, Symbols |
| Fixed Coordinates | Dynamic Coordinate Shift |
| Single Encryption Layer | Playfair + XOR Encryption |
| No Space Handling | Space Preservation |

---

##  Technologies Used

- Python
- Regular Expressions (`re`)
- Lists and Matrices
- String Manipulation
- Cryptography Concepts
- XOR Operations

---

##  Project Structure

```text
playfair_dk.py
README.md
