from pathlib import Path

def load_skill(skill_name):
    from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_skill(skill_name):
    skill_path = BASE_DIR / "skills" / f"{skill_name}.md"

    if not skill_path.exists():
        raise FileNotFoundError(f"Skill not found: {skill_path}")

    return skill_path.read_text(encoding="utf-8")

    if not skill_path.exists():
        raise FileNotFoundError(f"Skill not found: {skill_name}")

    return skill_path.read_text(encoding="utf-8")