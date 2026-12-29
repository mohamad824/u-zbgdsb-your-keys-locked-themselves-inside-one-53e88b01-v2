import os

SENTENCE = (
    "After six years sat on in your back pocket and jangled awake at 6am, "
    "we're house-sitting ourselves tonight; the spare key is under the mat, "
    "so knock after our show ends."
)

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
