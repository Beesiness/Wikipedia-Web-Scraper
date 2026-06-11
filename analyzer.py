import textGrabber
import textPreprocessor
import buildDataset
import top5Words
import TFIDFAnalyzer

def main():
    print("\n Part 1: Web Scraping: ")
    textGrabber.main()

    print("\n Part 2: Text Preprocessing: ")
    textPreprocessor.main()

    print("\n Part 3: Building a Dataset: ")
    buildDataset.main()

    print("\n Part 4: Most Common Words: ")
    top5Words.main()

    print("\n Part 5: TF-IDF Similarity Analysis: ")
    TFIDFAnalyzer.main()


if __name__ == "__main__":
    main()