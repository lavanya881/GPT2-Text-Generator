from datasets import load_dataset

dataset = load_dataset("text", data_files={"train": "dataset.txt"})

def tokenize_function(examples):
    return tokenizer(examples["text"], truncation=True)

tokenized_datasets = dataset.map(tokenize_function, batched=True)