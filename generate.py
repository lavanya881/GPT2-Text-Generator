prompt = "Artificial intelligence"

inputs = tokenizer.encode(prompt, return_tensors="pt")

outputs = model.generate(
    inputs,
    max_length=50,
    num_return_sequences=1
)

print(tokenizer.decode(outputs[0]))