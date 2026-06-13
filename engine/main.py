import json

from skill_loader import load_skill
from llm_runner import run_llm

# Load markdown skill
skill = load_skill("sprint_summary")

# Load JIRA data
with open("../data/jira_sample.json", "r") as f:
    jira_data = json.load(f)

# Build final prompt
prompt = f"""
{skill}

JIRA DATA:
{json.dumps(jira_data, indent=2)}
"""

# Run model
result = run_llm(prompt)

print("\n========== AI OUTPUT ==========\n")
print(result)