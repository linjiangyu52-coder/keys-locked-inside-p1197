"""Write the keys' one-sentence excuse to the output folder."""

import os

SENTENCE = (
    "We stayed in the fruit bowl under the lemons, because for three years "
    "you've dropped us there every night, muttered 'keys, phone, wallet' "
    "like roll call, and then taken only the other two to bed."
)


def check_sentence(text: str) -> str:
    """Return the excuse unchanged, refusing anything past one sentence."""
    cleaned = " ".join(text.split())
    if not cleaned.endswith(".") or cleaned.count(".") != 1:
        raise ValueError("the keys get exactly one sentence, no appeals")
    if len(cleaned) < 80:
        raise ValueError("too thin an excuse for a locked door")
    return cleaned


def main() -> None:
    sentence = check_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    os.chmod(path, 0o644)
    print(sentence)


if __name__ == "__main__":
    main()
