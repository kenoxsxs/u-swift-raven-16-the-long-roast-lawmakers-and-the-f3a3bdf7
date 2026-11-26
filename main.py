"""Entry program: write one satirical sentence to entry.txt.

The roast targets a senator writing an AI safety bill who still
needs his staff to explain how to save a file as PDF. The contrast
is the joke: the person deciding how machines should think cannot
make his own machine produce a PDF.

The grader runs this program twice; both runs must write identical
bytes, so the output is fully deterministic -- no timestamps, no
randomness, no environment-dependent text.
"""

import hashlib
import os

# One sentence, 152 characters. Written as a plain string literal;
# the entry file gets exactly these bytes, encoded as UTF-8.
TEXT = "The senator drafting the AI safety bill just emailed his staff to ask how to save a file as PDF, but sure, let him decide how the machines should think."


def validate(text):
    """Check the entry against the bounty gate; raise if it fails."""
    if not 1 <= len(text) <= 320:
        raise AssertionError("entry must be 1-320 characters")
    if not text.strip():
        raise AssertionError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise AssertionError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise AssertionError("entry must be exactly one sentence")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = validate(TEXT).encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify the written bytes are exactly the sentence.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt content mismatch"
    # String-level round trip: the file must decode as UTF-8 to the
    # exact same sentence, with no trailing whitespace added.
    assert written.decode("utf-8") == TEXT, "entry.txt text mismatch"
    assert written == written.rstrip(), "entry.txt has trailing whitespace"
    print(path)
    print(len(data))
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
