from transformers import pipeline

generator = pipeline("text-generation")

result = generator(
    "Artificial intelligence is",
    max_new_tokens=30
)

print(result)