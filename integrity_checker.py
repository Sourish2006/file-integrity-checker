import hashlib
import json
import os
from datetime import datetime

DATA_FILE = "file_hashes.json"

def calculate_hash(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        return None

def load_baseline():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_baseline(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def create_baseline(folder):
    print(f"\n📁 Creating baseline for: {folder}")
    baseline = {}

    for root, _, files in os.walk(folder):
        for file in files:
            filepath = os.path.join(root, file)
            file_hash = calculate_hash(filepath)
            if file_hash:
                baseline[filepath] = file_hash

    save_baseline(baseline)
    print(f"✅ Baseline created! {len(baseline)} files recorded.")
    print(f"⏱️  {datetime.now()}")

def check_integrity(folder):
    print(f"\n🔍 Checking integrity for: {folder}")
    baseline = load_baseline()

    if not baseline:
        print("❌ No baseline found! Create one first.")
        return

    current_files = {}
    for root, _, files in os.walk(folder):
        for file in files:
            filepath = os.path.join(root, file)
            file_hash = calculate_hash(filepath)
            if file_hash:
                current_files[filepath] = file_hash

    modified = []
    deleted = []
    new = []

    for filepath, old_hash in baseline.items():
        if filepath not in current_files:
            deleted.append(filepath)
        elif current_files[filepath] != old_hash:
            modified.append(filepath)

    for filepath in current_files:
        if filepath not in baseline:
            new.append(filepath)

    print(f"\n✅ Check complete! {datetime.now()}\n")

    if modified:
        print("🔴 MODIFIED files:")
        for f in modified:
            print(f"  → {f}")
    if deleted:
        print("\n🟠 DELETED files:")
        for f in deleted:
            print(f"  → {f}")
    if new:
        print("\n🟡 NEW files:")
        for f in new:
            print(f"  → {f}")

    if not modified and not deleted and not new:
        print("🟢 No changes detected. All files intact!")

def main():
    print("=" * 50)
    print("     🛡️  File Integrity Checker")
    print("=" * 50)
    print("⚠️  For educational purposes only.\n")

    folder = input("Enter folder path to monitor: ")

    if not os.path.isdir(folder):
        print("❌ Invalid folder path!")
        return

    while True:
        print("\n1. Create Baseline")
        print("2. Check Integrity")
        print("3. Exit")
        choice = input("Choice: ")

        if choice == "1":
            create_baseline(folder)
        elif choice == "2":
            check_integrity(folder)
        elif choice == "3":
            print("Goodbye! Stay secure! 🔐")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()