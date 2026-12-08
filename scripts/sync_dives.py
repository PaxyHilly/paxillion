import json
import urllib.request

DATASET_URL = "https://githubusercontent.com"

def main():
    req = urllib.request.urlopen(DATASET_URL)
    raw_dives = json.loads(req.read().decode("utf-8"))

    # Transform krillion-dataset structure to match Deep-Dive.html's JSON schema
    formatted_dives = []
    for dive in raw_dives:
        formatted_prompts = []
        for prompt in dive.get("prompts", []):
            answers_by_tier = {}
            for tier in prompt.get("tiers", []):
                answers_by_tier[tier["name"]] = tier.get("picks", [])
            
            formatted_prompts.append({
                "dive_number": dive.get("n"),
                "date": dive.get("date"),
                "prompt": prompt.get("q"),
                "tiers": answers_by_tier
            })
        formatted_dives.append({
            "id": dive.get("n"),
            "date": dive.get("date"),
            "prompts": formatted_prompts
        })

    with open("dives.json", "w", encoding="utf-8") as f:
        json.dump(formatted_dives, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    main()
