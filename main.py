import os
from typing import Dict

def analyze_text_file(file_path: str) -> Dict[str, int]:
    """
    Analyze a text file and return its word count, character count, and average sentence length.

    Args:
        file_path (str): The path to the text file.

    Returns:
        Dict[str, int]: A dictionary containing the word count, character count, and average sentence length.
    """

    try:
        with open(file_path, 'r') as file:
            # Read the entire file into a string
            content = file.read()

            # Split the content into words
            words = content.split()

            # Calculate the word count
            word_count = len(words)

            # Calculate the character count
            char_count = len(content)

            # Split the content into sentences
            sentences = content.replace('?', '.').replace('!', '.').split('.')

            # Remove empty strings (in case of multiple consecutive spaces)
            sentences = [sentence.strip() for sentence in sentences if sentence.strip()]

            # Calculate the average sentence length
            avg_sentence_len = sum(len(sentence.split()) for sentence in sentences) / len(sentences)

            return {
                'word_count': word_count,
                'char_count': char_count,
                'avg_sentence_len': avg_sentence_len
            }

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return None

    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return None


def main() -> None:
    """
    Main function to demonstrate the usage of the analyze_text_file function.
    """

    # Example usage
    file_path = 'example.txt'
    analysis = analyze_text_file(file_path)

    if analysis:
        print("Analysis:")
        for key, value in analysis.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()