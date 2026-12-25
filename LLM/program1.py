# ============================================
# MINI GPT - BEGINNER VERSION
# ============================================

# Concepts Covered:
# 1. Tokenization
# 2. Embeddings
# 3. Neural Networks
# 4. PyTorch
# 5. Training
# 6. Loss Function
# 7. Backpropagation
# 8. Gradient Descent
# 9. Text Generation
# 10. Softmax Probabilities

# ============================================
# STEP 1 - IMPORT LIBRARIES
# ============================================

import torch
import torch.nn as nn
import torch.nn.functional as F

# ============================================
# STEP 2 - CREATE SMALL DATASET
# ============================================

text = """
hello world
how are you
i am learning ai
ai is amazing
python is fun
"""

# ============================================
# STEP 3 - TOKENIZATION
# ============================================

# unique characters
chars = sorted(list(set(text)))

# vocabulary size
vocab_size = len(chars)

print("Characters:")
print(chars)

print("\nVocabulary Size:")
print(vocab_size)

# character -> integer
stoi = { ch:i for i,ch in enumerate(chars) }

# integer -> character
itos = { i:ch for i,ch in enumerate(chars) }

# encode function
def encode(s):
    return [stoi[c] for c in s]

# decode function
def decode(l):
    return ''.join([itos[i] for i in l])

# convert text to numbers
data = torch.tensor(encode(text), dtype=torch.long)

print("\nEncoded Data:")
print(data[:50])

# ============================================
# STEP 4 - CREATE INPUTS AND TARGETS
# ============================================

# input sequence length
block_size = 8

x = data[:block_size]
y = data[1:block_size+1]

print("\nInput Tokens:")
print(x)

print("\nTarget Tokens:")
print(y)

print("\nInput Characters:")
print(decode(x.tolist()))

print("\nTarget Characters:")
print(decode(y.tolist()))

# ============================================
# STEP 5 - BUILD MINI GPT MODEL
# ============================================

class MiniGPT(nn.Module):

    def __init__(self, vocab_size):

        super().__init__()

        # embedding layer
        self.embedding = nn.Embedding(vocab_size, 32)

        # neural network layer
        self.linear1 = nn.Linear(32, 64)

        # output layer
        self.linear2 = nn.Linear(64, vocab_size)

    def forward(self, x):

        # convert tokens -> embeddings
        x = self.embedding(x)

        # hidden neural network
        x = self.linear1(x)

        # activation function
        x = F.relu(x)

        # final prediction layer
        logits = self.linear2(x)

        return logits

# create model
model = MiniGPT(vocab_size)

print("\nModel Created Successfully!")

# ============================================
# STEP 6 - LOSS FUNCTION
# ============================================

loss_fn = nn.CrossEntropyLoss()

# ============================================
# STEP 7 - OPTIMIZER
# ============================================

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)

# ============================================
# STEP 8 - TRAINING LOOP
# ============================================

print("\nTraining Started...\n")

for step in range(1000):

    # forward pass
    logits = model(x)

    # calculate loss
    loss = loss_fn(
        logits.view(-1, vocab_size),
        y.view(-1)
    )

    # clear old gradients
    optimizer.zero_grad()

    # backpropagation
    loss.backward()

    # update weights
    optimizer.step()

    # print loss
    if step % 100 == 0:
        print(f"Step {step} | Loss: {loss.item():.4f}")

print("\nTraining Finished!")

# ============================================
# STEP 9 - TEXT GENERATION
# ============================================

print("\nGenerating Text...\n")

# starting character
start_char = "h"

# convert to token
idx = torch.tensor([stoi[start_char]], dtype=torch.long)

generated_tokens = idx.tolist()

# generate characters
for _ in range(50):

    # get predictions
    logits = model(idx)

    # last token prediction
    logits = logits[-1]

    # convert to probabilities
    probs = F.softmax(logits, dim=0)

    # sample next token
    next_idx = torch.multinomial(
        probs,
        num_samples=1
    ).item()

    # add token
    generated_tokens.append(next_idx)

    # update input
    idx = torch.tensor([next_idx], dtype=torch.long)

# decode generated text
generated_text = decode(generated_tokens)

print("Generated Text:\n")
print(generated_text)

# ============================================
# STEP 10 - TEST EMBEDDINGS
# ============================================

print("\nEmbedding Example:\n")

sample_char = "a"

sample_idx = torch.tensor([stoi[sample_char]])

embedding_vector = model.embedding(sample_idx)

print(f"Character: {sample_char}")

print("\nEmbedding Vector:")
print(embedding_vector)

print("\nEmbedding Shape:")
print(embedding_vector.shape)

# ============================================
# STEP 11 - PREDICT NEXT CHARACTER
# ============================================

print("\nNext Character Prediction:\n")

test_input = "h"

test_idx = torch.tensor(
    [stoi[c] for c in test_input],
    dtype=torch.long
)

logits = model(test_idx)

probs = F.softmax(logits[-1], dim=0)

predicted_idx = torch.argmax(probs).item()

predicted_char = itos[predicted_idx]

print(f"Input Character : {test_input}")
print(f"Predicted Next Character : {predicted_char}")

# ============================================
# END OF PROJECT
# ============================================

print("\nMini GPT Project Completed Successfully!")