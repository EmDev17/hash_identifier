#!/usr/bin/env python3

import re

def identify_hash(hash_value):
    length = len(hash_value)

    hash_patterns = {
        "MD5": r"^[a-fA-F0-9]{32}$",
        "SHA-1": r"^[a-fA-F0-9]{40}$",
        "SHA-224": r"^[a-fA-F0-9]{56}$",
        "SHA-256": r"^[a-fA-F0-9]{64}$",
        "SHA-384": r"^[a-fA-F0-9]{96}$",
        "SHA-512": r"^[a-fA-F0-9]{128}$",
        "NTLM": r"^[a-fA-F0-9]{32}$",
        "MySQL 5+": r"^\*[A-F0-9]{40}$",
        "bcrypt": r"^\$2[aby]\$.{56}$"
    }

    possible_hashes = []

    for hash_name, pattern in hash_patterns.items():
        if re.match(pattern, hash_value):
            possible_hashes.append(hash_name)

    if possible_hashes:
        return possible_hashes
    else:
        return ["Unknown or unsupported hash type"]

def main():
    print("=== Hash Identifier ===")
    user_hash = input("Enter hash: ").strip()

    results = identify_hash(user_hash)

    print("\nPossible hash type(s):")
    for h in results:
        print(f"- {h}")

if __name__ == "__main__":
    main()
