import os
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Directory paths
INPUT_DIR = "wikipedia_pages"
OUTPUT_DIR = "wikipedia_Corpus"

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    
    # Tokenization
    tokens = word_tokenize(text)
    # Remove non-alphabetic tokens
    tokens = [token for token in tokens if token.isalpha()]

    # Stop word elimination
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words]
    print(f"Removed stop words, {len(tokens)} words remaining") # Debugging

    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    print(f"Lematized text, {len(tokens)} tokens remaining")   # Debugging

    # Join tokens back into text
    cleaned_text = ' '.join(tokens)
    
    return cleaned_text


def process_documents():
    # Create output directory if it doesn't exist
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created directory: {OUTPUT_DIR}\n")
    
    # Get all .txt files from input directory
    if not os.path.exists(INPUT_DIR):
        print(f"Input directory {INPUT_DIR} not found")
        return

    txt_files = sorted([file for file in os.listdir(INPUT_DIR) if file.endswith('.txt')])

    print(f"Found {len(txt_files)} documents to process\n")     # Debugging

    for i, filename in enumerate(txt_files, 1):
        print(f"\n[{i}/{len(txt_files)}] Processing: {filename}")
        
        # Read the raw text
        input_path = os.path.join(INPUT_DIR, filename)
        with open(input_path, 'r') as f:
            raw_text = f.read()
        
        # Preprocess the text
        cleaned_text = preprocess_text(raw_text)    # Goes through all parts of text cleaning
        
        # Save the cleaned text
        output_path = os.path.join(OUTPUT_DIR, filename)
        with open(output_path, 'w') as f:
            f.write(cleaned_text)
        
        print(f"Saved cleaned text to: {output_path}")
    

def main():
    print(f"Processing Wikipedia Documents from {INPUT_DIR}/ to {OUTPUT_DIR}/")
    process_documents()
    print("\nDocuments processed successfully!")

if __name__ == "__main__":
    main()
