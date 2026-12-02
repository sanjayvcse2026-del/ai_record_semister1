# Experiment 11: Role-Based, Zero-Shot, One-Shot and Few-Shot Prompting
import pandas as pd

df = pd.read_csv("experiment_11_prompting_techniques.csv")

positive_words = {
    "quick",
    "perfectly",
    "excellent",
    "helpful",
    "love",
    "early",
    "great",
}
negative_words = {
    "poor",
    "dull",
    "stopped",
    "broken",
    "slow",
    "unavailable",
}


def sentiment_demo(sentence):
    words = set(
        str(sentence).lower().replace(".", "").replace(",", "").split()
    )
    score = len(words & positive_words) - len(words & negative_words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


def construct_prompt(row):
    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"
    if technique == "One-Shot":
        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. New input: {text}"
        )
    if technique == "Few-Shot":
        return (
            f"You are a {role}. {task}. Examples: "
            "Excellent service -> Positive; Poor quality -> Negative. "
            f"New input: {text}"
        )
    return f"Act as a {role}. {task}: {text}"


print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
    prompt = construct_prompt(row)
    task_lower = str(row["Task"]).lower()
    if "sentiment" in task_lower:
        response = sentiment_demo(row["Input_Text"])
    elif "priority" in task_lower:
        response = (
            "High"
            if "unavailable" in str(row["Input_Text"]).lower()
            else "Low"
        )
    else:
        response = (
            "Suggested rewrite: Please share the project file at your earliest convenience."
        )

    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")
    print("Constructed prompt:", prompt)
    print("Python demonstration response:", response)

print(
    "\nDemonstration completed. Responses use predefined Python rules, not a live LLM."
)