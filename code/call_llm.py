
import os
import json
import time
from pathlib import Path
import google.generativeai as genai

# ---------------------------
# CONFIG
# ---------------------------

os.environ["GOOGLE_API_KEY"] = "AIza***************************"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
model = genai.GenerativeModel("gemini-1.5-flash-latest")

INPUT_FOLDER = r"data\llm_input_data"
OUTPUT_FILE = r"outputs\latest_gemini_results.json"
MAX_CHARS = 90000
SLEEP_BETWEEN_CALLS = 25  # seconds

# ---------------------------
# LLM PROMPT
# ---------------------------
def build_prompt(contract_text):
    return f"""
You are a legal contract analysis assistant.

From the contract text provided, find and extract:
1. The **Termination Clause** (entire text)
2. The **Confidentiality Clause** (entire text)
3. The **Liability Clause** (entire text)

For each clause, identify:
- conditions: When it applies
- duration_or_notice / duration: How long it lasts or required notice period
- responsible_parties: Who is bound by it
- penalties: Consequences of violation

If a field is not mentioned, return "Not specified" — do not guess.

Also produce a **100–150 word summary** of the agreement.

Return ONLY valid JSON, no markdown, no explanations, no extra text, using this structure:

{{
  "termination_clause": {{
    "text": "...",
    "details": {{
      "conditions": "...",
      "duration_or_notice": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }}
  }},
  "confidentiality_clause": {{
    "text": "...",
    "details": {{
      "scope": "...",
      "duration": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }}
  }},
  "liability_clause": {{
    "text": "...",
    "details": {{
      "scope": "...",
      "limitations": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }}
  }},
  "summary": "..."
}}

--- CONTRACT TEXT START ---
{contract_text}
--- CONTRACT TEXT END ---
"""

# ---------------------------
# Main Processing
# ---------------------------
results = []

for file in Path(INPUT_FOLDER).glob("*.txt"):
    with open(file, "r", encoding="utf-8") as f:
        text = f.read()

    # Optional chunking (just in case)
    trimmed_text = text[:MAX_CHARS] if len(text) > MAX_CHARS else text

    prompt = build_prompt(trimmed_text)

    try:
        response = model.generate_content(prompt)
        raw_output = response.text.strip()

        # Clean JSON if wrapped in markdown
        if raw_output.startswith("```"):
            raw_output = raw_output.strip("`")
            raw_output = raw_output[raw_output.find("{"):raw_output.rfind("}")+1]

        parsed_json = json.loads(raw_output)

        results.append({
            "contract_id": file.stem,
            "response": parsed_json
        })
        print(f"Processed: {file.name}")

    except Exception as e:
        print(f"Error processing {file.name}: {str(e)}")

    time.sleep(SLEEP_BETWEEN_CALLS)

# Save results
os.makedirs(Path(OUTPUT_FILE).parent, exist_ok=True)
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print(f"Extraction complete! Saved to {OUTPUT_FILE}")
