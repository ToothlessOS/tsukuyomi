from pathlib import Path


_PROMPT_DIR = Path(__file__).resolve().parent


def build_prompt() -> str:
    """Read the system and user prompt templates from disk and return a full prompt."""
    system_prompt = (_PROMPT_DIR / "sys_prompt.md").read_text(encoding="utf-8")
    user_prompt = (_PROMPT_DIR / "user_prompt.md").read_text(encoding="utf-8")

    return f"{system_prompt}\n\n{user_prompt}"


if __name__ == "__main__":
    print(build_prompt())
