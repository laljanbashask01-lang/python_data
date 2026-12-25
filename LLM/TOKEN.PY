text = "I love pizza"

words = text.split()
print(words)

vocab = {}

for i, word in enumerate(words):
    print(i,word)
    vocab[word] = i

tokens = [vocab[word] for word in words]

print(tokens)