import os
import random
import shutil

source_dir = r"assignment\data\full_contract_pdf"
output_dir = r"data\random_50_subset_data"
os.makedirs(output_dir, exist_ok=True)


# Recursively get all PDF files
pdf_paths = []
for root, _, files in os.walk(source_dir):
    for file in files:
        if file.lower().endswith(".pdf"):
            pdf_paths.append(os.path.join(root, file))

if not pdf_paths:
    raise ValueError("No PDF files found in the source directory or subfolders.")

# Adjust sample size if fewer than 50 files exist
sample_size = min(50, len(pdf_paths))

# Randomly select PDFs
sampled_pdfs = random.sample(pdf_paths, sample_size)

# Copy them to destination (keeping only file name, not subfolder structure)
for file_path in sampled_pdfs:
    shutil.copy(file_path, os.path.join(output_dir, os.path.basename(file_path)))

print(f"Selected {sample_size} PDFs out of {len(pdf_paths)} total.")

