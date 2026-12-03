
from pathlib import Path


PROMPTS_DIR = Path(__file__).parent / "prompts"


def load_prompt(name, version, **variables):
    """
    Load a prompt file and fill its template variables.

    Example:
    load_prompt("classifier", "v1", ticket="I was charged twice")
    """

    filename = f"{name}_{version}.txt"
    filepath = PROMPTS_DIR / filename

    if not filepath.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {filepath}"
        )

    prompt_text = filepath.read_text(encoding="utf-8")

    return prompt_text.format(**variables)


# Example usage
if __name__ == "__main__":
    ticket = "I was charged twice"

    prompt = load_prompt(
        "classifier",
        "v1",
        ticket=ticket
    )

    print(prompt)
