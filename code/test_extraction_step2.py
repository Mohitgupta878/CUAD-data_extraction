

import fitz  # PyMuPDF
import os

input_folder = r"data\random_50_subset_data"
output_folder = r"data\llm_input_data"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.endswith(".pdf"):
        doc = fitz.open(os.path.join(input_folder, filename))
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()

        with open(os.path.join(output_folder, filename.replace(".pdf", ".txt")), "w", encoding="utf-8") as f:
            f.write(text)
