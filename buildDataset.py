import pandas as pd
import os

def build_dataset(input_dir="wikipedia_Corpus", raw_dir="wikipedia_pages", output_file="data.csv"):
    if not os.path.exists(raw_dir):
        print(f"Error: Raw pages directory '{raw_dir}' not found.")

    if not os.path.exists(input_dir):
        print(f"Error: Cleaned input directory '{input_dir}' not found.")
        return

    # Collect filenames present in the cleaned directory
    txt_files = sorted([file for file in os.listdir(input_dir) if file.endswith('.txt')])

    if not txt_files:
        print(f"No .txt files found in {input_dir}")
        return

    print(f"Found {len(txt_files)} cleaned documents to build dataset\n")   # Debugging

    rows = []

    for i, filename in enumerate(txt_files, 1):
        print(f"[{i}/{len(txt_files)}] Reading: {filename}")

        # Defaults
        raw_text = ""
        cleaned_text = ""
        title_part = filename
        doc_id = i

        # Attempting to gather document id and title from filename
        parts = filename.split('_', 1)
        if len(parts) == 2 and parts[0].isdigit():
            doc_id = int(parts[0])      # Document ID from file's leading number
            title_part = parts[1]       # Title part after the leading number and first underscore
        else:
            # No leading number: use filename (without extension) as title
            title_part = filename

        # Remove .txt extension for title
        title = title_part.rsplit('.txt', 1)[0]

        # Read raw text
        raw_path = os.path.join(raw_dir, filename)
        if os.path.exists(raw_path):
            try:
                with open(raw_path, 'r') as f:
                    raw_text = f.read()
            except Exception as rawError:
                print(f"Error: Could not read raw file {raw_path}: {rawError}")
                raw_text = ""       # Defaulting to empty string if somehow raw text isn't read

        # Read cleaned text
        cleaned_path = os.path.join(input_dir, filename)
        try:
            with open(cleaned_path, 'r') as f:
                cleaned_text = f.read()
        except Exception as cleanError:
            print(f"Error: Could not read cleaned file {cleaned_path}: {cleanError}")
            cleaned_text = ""   # Defaulting to empty string if somehow cleaned text isn't read

        rows.append({
            'document_id': doc_id,
            'filename': filename,
            'title': title,
            'raw_text': raw_text,
            'cleaned_text': cleaned_text
        })  # Placing data into dictionary for conversion to dataframe

    # Create DataFrame and save to CSV
    df = pd.DataFrame(rows)

    print(f"\nDataset built successfully and saved to: {output_file}")

def main():
    build_dataset()

if __name__ == "__main__":
    main()