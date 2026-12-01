import os

LINE = "I tried to join from the bathroom at 8:59 and only realized after waving hello that my camera was on and my towel was not."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
