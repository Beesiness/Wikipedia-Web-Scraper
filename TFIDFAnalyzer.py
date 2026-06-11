import os
import pandas as pd
import numpy as np      # For use in finding top similar documents
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def build_tfidf_similarity(input_csv="data.csv", output_file="tfidf_similarity.csv", top_similar=3):
    # Load dataset 
    docs = []   # List of cleaned text documents for vectorization
    meta = []   # List of document id's and filenames for use with later printing top similar documents

    if os.path.exists(input_csv):
        df = pd.read_csv(input_csv, dtype={'document_id': object, 'filename': object})
        if 'cleaned_text' in df.columns and not df['cleaned_text'].isnull().all():  # Checking if 'cleaned_text' column exists and isn't null
            for _, row in df.iterrows():
                doc_id = str(row.get('document_id', ''))
                fname = row.get('filename', '')
                text = row.get('cleaned_text', '')
                docs.append("" if pd.isna(text) else str(text)) # If statement here handles NaN values in cleaned_text by defaulting to ""
                meta.append({'document_id': doc_id, 'filename': fname})
   
    # Checking for data
    if not docs:
        print("No documents found to analyze.")     # Hopefully this won't happen
        return

    # Vectorize
    vectorizer = TfidfVectorizer(token_pattern=r'(?u)\b\w+\b')  # Using regex expression provided by Copilot which preserves most "unique" words as tokens
    X = vectorizer.fit_transform(docs)

    # Cosine similarity matrix
    similarity_matrix = cosine_similarity(X)

    ids = [m.get('document_id', str(i+1)) for i, m in enumerate(meta)]  # Extracting document ids, defaulting to string of index+1 if 'document_id' is missing
    filenames = [m.get('filename','') for m in meta]    # Extracting filenames for printing top similar docs

    similarity_df = pd.DataFrame(similarity_matrix, index=ids, columns=ids)     # Creating Dataframe with both index and columns as ids
    similarity_df.to_csv(output_file, index=True, index_label="Doc Id ")  # Writing the similarity matrix to a CSV file with index labels

    print(f"TF-IDF similarity matrix written to: {output_file}")    # Debugging
    print()

    print("Top similar documents for each document:")
    # Below will print top similar documents for easier parsing of similarity matrix (for reflection)
    numDocs = similarity_matrix.shape[0] 
    for i in range(numDocs):
        row = similarity_matrix[i].copy()   #Copying matrix to avoid modifying original

        row[i] = -1.0   #Setting self to -1.0 so it isn't reasonably considered for top similar

        # Used Copilot for finding the top indices using numpy
        top_indices = np.argsort(row)[::-1][:top_similar]  # Get indices of top similar documents
        top_list = [(ids[j], float(row[j]), filenames[j]) for j in top_indices]   # Creating list of tuples with document id, similarity score, and filename values

        print(f"Doc {ids[i]}: {filenames[i]}, top-{top_similar} similar: {top_list}")

        for rank, (other_id, score, fname) in enumerate(top_list, start=1):
            print(f"  {rank}. id={other_id}  score={score:.4f}  file={fname}")

        print()

def main():
    build_tfidf_similarity()

if __name__ == "__main__":
    main()