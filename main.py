# The dog's text, written to entry.txt for the judge.
# All lowercase, no greeting, straight to the emergency: the bowl
# is empty and this is not a drill. Then the second, darker
# matter -- a bag crinkled three rooms away, and the dog has
# questions. Hunger first, investigation second: priorities.
import os

MESSAGE = (
    "human. the bowl is empty. this is not a drill. also I heard "
    "a bag crinkle three rooms away and I have questions."
)


def send():
    # MAKEFUN_OUTPUT_DIR holds the entry.txt the judge reads.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    # 112 characters, inside the 160-character gate for the text.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    send()
