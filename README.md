
# CUAD Legal Clause Extraction using LLM (Gemini)

## Project Overview
This project processes the [CUAD Dataset](https://zenodo.org/records/4595826), a collection of legal contracts in PDF format, to automatically extract **Termination**, **Confidentiality**, and **Liability** clauses, along with detailed reasoning for each clause and a contract summary.

We use:
- **Random sampling** of contracts from the dataset
- **Text extraction** from PDFs
- **Chunking and LLM-based processing** (Google Gemini API)
- **JSON structured output**

---

## Folder Structure
```

CUAD-data\_extraction/
│
├── code/
│   ├── dataset\_selection\_step1.py   # Selects random PDF contracts from dataset
│   ├── test\_extraction\_step2.py     # Extracts raw text from PDFs
│   ├── call\_llm.py                  # Sends text to Gemini LLM for clause extraction
│
├── data/
│   └── full\_contract\_pdf/           # Original CUAD dataset (PDF format)
│
├── llm\_input\_data/                  # Processed text ready for LLM input
│
├── outputs/
│   └── latest\_gemini\_results.json   # Final structured output from LLM
│
├── random\_50\_subset\_data/           # Random subset of selected contracts
│
└── README.md                        # Project documentation

```

---

## Step-by-Step Workflow

### **1. Download the CUAD Dataset**
The dataset is downloaded from:
```

[https://zenodo.org/records/4595826](https://zenodo.org/records/4595826)

````
Extract it into the `data/full_contract_pdf/` directory.

---

### **2. Select a Random Subset of Contracts**
We select 50 random PDF files for processing using:
```bash
python code/dataset_selection_step1.py
````

* The script searches recursively inside `data/full_contract_pdf/`
* Selected files are saved into `random_50_subset_data/`

---

### **3. Extract Text from PDFs**

Run:

```bash
python code/test_extraction_step2.py
```

* Converts PDFs → plain text
* Saves extracted `.txt` files into `llm_input_data/`

---

### **4. Process with LLM**

Run:

```bash
python code/call_llm.py
```

* Sends each `.txt` file to **Google Gemini API**
* Extracts:

  * Termination Clause
  * Confidentiality Clause
  * Liability Clause
  * Detailed reasoning for each clause (conditions, duration, penalties, etc.)
  * 100–150 word summary of the contract
* Saves structured output into:

```
outputs/latest_gemini_results.json
```

---

## Output Format

Example JSON structure per contract:

```json
{
  "termination_clause": {
    "text": "...",
    "details": {
      "conditions": "...",
      "duration_or_notice": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }
  },
  "confidentiality_clause": {
    "text": "...",
    "details": {
      "scope": "...",
      "duration": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }
  },
  "liability_clause": {
    "text": "...",
    "details": {
      "scope": "...",
      "limitations": "...",
      "responsible_parties": "...",
      "penalties": "..."
    }
  },
  "summary": "..."
}
```

---

##  Notes

* **Quota Management**: The Gemini API free tier has request and token limits. We add delays between requests to avoid `429` rate limit errors.
* **Chunking**: Large contracts are split into smaller parts to prevent hallucinations and loss of context.
* **No Hardcoding**: The LLM is instructed to find clauses contextually (not just by fixed headings).

---

##  Requirements

Install dependencies:

```bash
pip install google-generativeai PyPDF2
```

Set your Google API Key:

```bash
export GOOGLE_API_KEY="your_api_key_here"  # Linux/Mac
set GOOGLE_API_KEY=your_api_key_here       # Windows
```

---

## Future Improvements

* Improve clause extraction accuracy with hybrid **Regex + LLM**
* Support for **multi-file context** in a single API call
* Add **evaluation metrics** for extraction quality


```
