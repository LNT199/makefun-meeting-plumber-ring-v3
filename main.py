import os

ENTRY = "Sorry, the plumber found my wedding ring, proposed to my wife, and I stayed to hear her answer."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} characters")

if __name__ == "__main__":
    main()
