
import pandas as pd
import re
import json


class FinancialTokenizer:

    def __init__(self):
        self.word_to_id = {}
        self.id_to_word = {}

        # Special tokens
        self.word_to_id["<PAD>"] = 0
        self.word_to_id["<UNK>"] = 1

        self.id_to_word[0] = "<PAD>"
        self.id_to_word[1] = "<UNK>"

    def tokenize(self, text):

        # Convert text to lowercase
        text = text.lower()

        # Split text into individual words and numbers
        tokens = re.findall(r"\b\w+\b", text)

        return tokens

    def build_vocabulary(self, questions):

        # Start assigning IDs after special tokens
        next_id = 2

        for question in questions:

            # Convert question into tokens
            tokens = self.tokenize(question)

            for token in tokens:

                # Add only new words
                if token not in self.word_to_id:

                    self.word_to_id[token] = next_id
                    self.id_to_word[next_id] = token

                    next_id += 1

        print("Vocabulary created successfully.")
        print("Vocabulary size:", len(self.word_to_id))

    def encode(self, text):

    # Convert text into tokens
     tokens = self.tokenize(text)

    # Convert tokens into numerical IDs
     token_ids = []

     for token in tokens:

        token_id = self.word_to_id.get(token, 1)

        token_ids.append(token_id)

     return token_ids
    
    def pad_sequence(self, token_ids, max_length):

     # Add padding if sequence is shorter
     if len(token_ids) < max_length:

        padding_length = max_length - len(token_ids)

        token_ids = token_ids + [0] * padding_length

     # Truncate if sequence is longer
     else:

        token_ids = token_ids[:max_length]

     return token_ids

    def save_vocabulary(self, file_path):

     with open(file_path, "w") as file:

        json.dump(self.word_to_id, file, indent=4)

     print("Vocabulary saved successfully.")


if __name__ == "__main__":

    # Create tokenizer
    tokenizer = FinancialTokenizer()

    # Load processed financial dataset
    df = pd.read_csv("dataset/processed_financial_questions.csv")

    # Get all cleaned questions
    questions = df["cleaned_question"].tolist()

    # Build vocabulary
    tokenizer.build_vocabulary(questions)

        # Save vocabulary
    tokenizer.save_vocabulary("dataset/vocabulary.json")

    # Display vocabulary
    print("\nVocabulary:")
    print(tokenizer.word_to_id)

    # Test numerical encoding
    question = "Calculate simple interest on 50000 at 10 percent for 2 years"

    encoded_question = tokenizer.encode(question)

    print("\nOriginal question:")
    print(question)

    print("\nEncoded question:")
    print(encoded_question)

        # Test unknown words
    unknown_question = "Calculate simple interest on 9000000"

    unknown_encoded = tokenizer.encode(unknown_question)

    print("\nUnknown word test:")
    print(unknown_question)
    print("Encoded:", unknown_encoded)

        # Test sequence padding

    question_1 = "calculate simple interest"
    question_2 = "calculate compound interest on 50000 for 2 years"

    encoded_1 = tokenizer.encode(question_1)
    encoded_2 = tokenizer.encode(question_2)

    # Set maximum sequence length
    max_length = 7

    padded_1 = tokenizer.pad_sequence(encoded_1, max_length)
    padded_2 = tokenizer.pad_sequence(encoded_2, max_length)

    print("\nPadding test:")

    print("Question 1:", padded_1)
    print("Question 2:", padded_2)

    print("Length 1:", len(padded_1))
    print("Length 2:", len(padded_2))