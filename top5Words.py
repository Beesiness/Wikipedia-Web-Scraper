import os
import csv
from collections import Counter
import pandas as pd


def build_top5(input_csv = "data.csv", output_file = "top5Words.csv"):
    output_rows = []

    if os.path.exists(input_csv):
        dataFrame = pd.read_csv(input_csv, dtype={'document_id': object, 'filename': object})
    else:
        print(f"Error: Input CSV file '{input_csv}' not found.")
        return

    # Process each row to compute top-5 words
    for index, row in dataFrame.iterrows():
        document_id = row.get('document_id')
        cleaned_text = row.get('cleaned_text', '') 

        tokens = cleaned_text.split()   # Tokenizing cleaned words by splitting on whitespace
        token_counts = Counter(tokens)  # Counting number of each token
        top_five = token_counts.most_common(5)  # Getting the 5 most common tokens and their counts

        flattenedList = []  # Creating a 'flattened' list of alternating words and word counts
        for word, count in top_five:
            flattenedList.extend([word, count])

        output_rows.append({
            'document_id': document_id,
            'word1': flattenedList[0], 'freq1': flattenedList[1],
            'word2': flattenedList[2], 'freq2': flattenedList[3],
            'word3': flattenedList[4], 'freq3': flattenedList[5],
            'word4': flattenedList[6], 'freq4': flattenedList[7],
            'word5': flattenedList[8], 'freq5': flattenedList[9],
        })

    # Write CSV output
    fieldnames = ['document_id', 'word1', 'freq1', 'word2', 'freq2', 'word3', 'freq3', 'word4', 'freq4', 'word5', 'freq5']

    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()    # Writing field names as header in the CSV file
        for out_row in output_rows:
            writer.writerow(out_row)

    print(f"Top 5 words successfully written to {output_file}")  # Debugging


def main():
    build_top5()


if __name__ == "__main__":
    main()