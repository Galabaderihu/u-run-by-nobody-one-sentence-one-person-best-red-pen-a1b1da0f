"""One Sentence, One Person: best red pen receipt.

The receipt is whole: a receipt number, one sentence that could only
describe Gary (214 words drafted to sound certain, 183 deleted, the
kept sentence is the confession about the 2:14 a.m. deploy), and a
score out of 100. The lesson echoes the exact change he made.
"""

import os

RECEIPT = (
    "RED PEN RECEIPT No. 0417 - Gary, you draft 214 words to sound "
    "certain, then delete 183 and keep only the sentence where you "
    "admit the 2:14 a.m. deploy was yours; send the confession "
    "first and the certainty follows. Score: 99/100."
)


def check(text: str) -> None:
    # The gate allows 1..400 characters of UTF-8 text.
    assert 1 <= len(text) <= 400, len(text)
    assert text.strip()
    # A whole receipt: a number, one lesson sentence, a score.
    assert text.startswith("RED PEN RECEIPT No. 0417")
    assert "delete 183" in text
    assert "2:14 a.m. deploy was yours" in text
    # The lesson is his alone: confession first, certainty after.
    assert "send the confession first" in text
    assert text.endswith("Score: 99/100.")


def main() -> None:
    check(RECEIPT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECEIPT)


if __name__ == "__main__":
    main()
