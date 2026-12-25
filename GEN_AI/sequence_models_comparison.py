"""
================================================================================
ONE DATASET, SIX ARCHITECTURES: NN -> RNN -> LSTM -> BiLSTM -> GRU -> Transformer
================================================================================

Goal: train every architecture you've studied on the EXACT SAME dataset so you
can see, in one place, how each one handles sequence/context differently.

Task   : Binary sentiment classification (positive / negative sentences)
Dataset: Built in-code (no internet download needed -> works anywhere).
         ~1000 sentences generated from templates, so word order and negation
         actually matter (e.g. "not good" vs "good") -- this is what lets you
         SEE the difference between a plain NN (bag-of-words, no order) and
         the sequence models (RNN/LSTM/GRU/BiLSTM/Transformer, order matters).

Run    : python3 sequence_models_comparison.py
Output : accuracy/params/time comparison table + a saved bar chart PNG.
"""

import time
import random
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

# ------------------------------------------------------------------
# 1. BUILD ONE DATASET (shared by every model below)
# ------------------------------------------------------------------
subjects   = ["the movie", "the food", "this phone", "the service", "the book",
              "this game", "the hotel", "the app", "the product", "her performance"]
pos_adj    = ["amazing", "great", "wonderful", "excellent", "fantastic", "brilliant", "superb"]
neg_adj    = ["terrible", "boring", "awful", "disappointing", "bad", "horrible", "poor"]
intensif   = ["very", "really", "absolutely", "quite", "surprisingly"]
negations  = ["not", "never", "hardly"]

def make_sentence():
    """Randomly build a sentence + true label. Negation flips the label,
    so a model that ignores WORD ORDER (like plain bag-of-words NN)
    will genuinely struggle here -- that's the point of the exercise."""
    subj = random.choice(subjects)
    negate = random.random() < 0.35            # 35% of sentences are negated
    use_intensifier = random.random() < 0.5

    if not negate:
        # plain sentence, no negation: adjective's own polarity IS the label
        use_positive = random.random() < 0.5
        adj = random.choice(pos_adj if use_positive else neg_adj)
        label = 1 if use_positive else 0
        words = [subj, "was"]
        if use_intensifier:
            words.append(random.choice(intensif))
        words.append(adj)
    else:
        # "the movie was not good" -> actually NEGATIVE (label=0) even though
        # "good" is a positive word. This is the classic bag-of-words trap.
        adj = random.choice(pos_adj if random.random() < 0.5 else neg_adj)
        base_positive = adj in pos_adj
        label = 0 if base_positive else 1   # negating a positive word -> negative, and vice versa
        words = [subj, "was", random.choice(negations)]
        if use_intensifier:
            words.append(random.choice(intensif))
        words.append(adj)

    return " ".join(words), label

N_SAMPLES = 1200
raw = [make_sentence() for _ in range(N_SAMPLES)]

# de-dup while keeping order, then shuffle
seen = set()
data = []
for s, l in raw:
    if s not in seen:
        seen.add(s)
        data.append((s, l))
random.shuffle(data)

texts  = [d[0] for d in data]
labels = np.array([d[1] for d in data], dtype="float32")

print(f"Dataset size after de-dup: {len(texts)} sentences")
print("Example rows:")
for s, l in data[:6]:
    print(f"  [{int(l)}] {s}")

# ------------------------------------------------------------------
# 2. TOKENIZE (shared preprocessing for every model)
# ------------------------------------------------------------------
VOCAB_SIZE = 2000
MAX_LEN    = 8   # sentences here are short (5-7 words)

vectorizer = layers.TextVectorization(
    max_tokens=VOCAB_SIZE,
    output_mode="int",
    output_sequence_length=MAX_LEN,
)
vectorizer.adapt(texts)

X = vectorizer(np.array(texts)).numpy()
y = labels

split = int(0.8 * len(X))
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]
print(f"\nTrain: {len(X_train)}  Test: {len(X_test)}  Vocab: {vectorizer.vocabulary_size()}\n")

EMBED_DIM = 32
EPOCHS    = 25
BATCH     = 32

def compile_and_train(model, name):
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    early_stop = keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=4, restore_best_weights=True
    )
    start = time.time()
    history = model.fit(
        X_train, y_train,
        validation_split=0.15,
        epochs=EPOCHS,
        batch_size=BATCH,
        callbacks=[early_stop],
        verbose=0,
    )
    elapsed = time.time() - start
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    n_params = model.count_params()
    print(f"{name:<28} | test_acc={acc:.3f} | params={n_params:>7,} | train_time={elapsed:5.1f}s")
    return {"name": name, "acc": acc, "params": n_params, "time": elapsed, "history": history}

results = []

# ------------------------------------------------------------------
# 3. PLAIN NEURAL NETWORK  (embedding averaged -> loses word order!)
#    This is the "no dependency / no sequence" baseline you described.
# ------------------------------------------------------------------
nn_model = keras.Sequential([
    layers.Input(shape=(MAX_LEN,)),
    layers.Embedding(VOCAB_SIZE, EMBED_DIM),
    layers.GlobalAveragePooling1D(),   # <-- averages all word vectors, order is destroyed
    layers.Dense(16, activation="relu"),
    layers.Dense(1, activation="sigmoid"),
], name="Plain_NN_bag_of_words")
results.append(compile_and_train(nn_model, "1. Plain NN (bag-of-words)"))

# ------------------------------------------------------------------
# 4. VANILLA RNN
# ------------------------------------------------------------------
rnn_model = keras.Sequential([
    layers.Input(shape=(MAX_LEN,)),
    layers.Embedding(VOCAB_SIZE, EMBED_DIM),
    layers.SimpleRNN(16),
    layers.Dense(1, activation="sigmoid"),
], name="Vanilla_RNN")
results.append(compile_and_train(rnn_model, "2. Vanilla RNN"))

# ------------------------------------------------------------------
# 5. LSTM
# ------------------------------------------------------------------
lstm_model = keras.Sequential([
    layers.Input(shape=(MAX_LEN,)),
    layers.Embedding(VOCAB_SIZE, EMBED_DIM),
    layers.LSTM(16),
    layers.Dense(1, activation="sigmoid"),
], name="LSTM")
results.append(compile_and_train(lstm_model, "3. LSTM"))

# ------------------------------------------------------------------
# 6. BIDIRECTIONAL LSTM
# ------------------------------------------------------------------
bilstm_model = keras.Sequential([
    layers.Input(shape=(MAX_LEN,)),
    layers.Embedding(VOCAB_SIZE, EMBED_DIM),
    layers.Bidirectional(layers.LSTM(16)),
    layers.Dense(1, activation="sigmoid"),
], name="BiLSTM")
results.append(compile_and_train(bilstm_model, "4. Bidirectional LSTM"))

# ------------------------------------------------------------------
# 7. GRU
# ------------------------------------------------------------------
gru_model = keras.Sequential([
    layers.Input(shape=(MAX_LEN,)),
    layers.Embedding(VOCAB_SIZE, EMBED_DIM),
    layers.GRU(16),
    layers.Dense(1, activation="sigmoid"),
], name="GRU")
results.append(compile_and_train(gru_model, "5. GRU"))

# ------------------------------------------------------------------
# 8. TRANSFORMER ENCODER (self-attention block, built from scratch)
# ------------------------------------------------------------------
class TransformerBlock(layers.Layer):
    def __init__(self, embed_dim, num_heads, ff_dim, **kwargs):
        super().__init__(**kwargs)
        self.att = layers.MultiHeadAttention(num_heads=num_heads, key_dim=embed_dim)
        self.ffn = keras.Sequential([
            layers.Dense(ff_dim, activation="relu"),
            layers.Dense(embed_dim),
        ])
        self.norm1 = layers.LayerNormalization(epsilon=1e-6)
        self.norm2 = layers.LayerNormalization(epsilon=1e-6)

    def call(self, x):
        # self-attention: every word looks at every other word in the sentence
        attn_out = self.att(x, x)
        x = self.norm1(x + attn_out)          # residual + norm
        ffn_out = self.ffn(x)
        return self.norm2(x + ffn_out)        # residual + norm

class PositionEmbedding(layers.Layer):
    """Transformers see the whole sequence at once (no built-in order like
    RNN has), so we add a learned position vector to each word vector."""
    def __init__(self, max_len, embed_dim, **kwargs):
        super().__init__(**kwargs)
        self.pos_emb = layers.Embedding(input_dim=max_len, output_dim=embed_dim)

    def call(self, x):
        positions = tf.range(start=0, limit=tf.shape(x)[1], delta=1)
        return x + self.pos_emb(positions)

inputs = layers.Input(shape=(MAX_LEN,))
x = layers.Embedding(VOCAB_SIZE, EMBED_DIM)(inputs)
x = PositionEmbedding(MAX_LEN, EMBED_DIM)(x)
x = TransformerBlock(EMBED_DIM, num_heads=2, ff_dim=32)(x)
x = layers.GlobalAveragePooling1D()(x)
outputs = layers.Dense(1, activation="sigmoid")(x)
transformer_model = keras.Model(inputs, outputs, name="Transformer_Encoder")
results.append(compile_and_train(transformer_model, "6. Transformer (self-attention)"))

# ------------------------------------------------------------------
# 9. FINAL COMPARISON TABLE
# ------------------------------------------------------------------
print("\n" + "=" * 70)
print("FINAL COMPARISON (same dataset, same train/test split, same epochs)")
print("=" * 70)
print(f"{'Model':<32}{'Test Acc':>10}{'Params':>12}{'Time(s)':>10}")
for r in results:
    print(f"{r['name']:<32}{r['acc']*100:>9.1f}%{r['params']:>12,}{r['time']:>10.1f}")

best = max(results, key=lambda r: r["acc"])
print(f"\nBest test accuracy: {best['name']} ({best['acc']*100:.1f}%)")

print("""
NOTE on the Plain NN score: with a tiny, controlled vocabulary like this one,
a bag-of-words model can sometimes reach high accuracy too -- it can learn
"not/never/hardly are present somewhere" as a standalone signal, even without
knowing WHERE they are. That shortcut stops working as soon as text gets
longer, more varied, and semantically richer (e.g. real reviews, real news
articles like your fake-news LSTM project) -- that's exactly where RNN/LSTM/
GRU/BiLSTM/Transformer earn their keep, because they encode WHERE each word
sits relative to the others, not just whether it showed up.
""")

# ------------------------------------------------------------------
# 10. SAVE A COMPARISON CHART
# ------------------------------------------------------------------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

names = [r["name"].split(". ")[1] for r in results]
accs  = [r["acc"] * 100 for r in results]
times = [r["time"] for r in results]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

bars1 = ax1.bar(names, accs, color="#4C72B0")
ax1.set_title("Test Accuracy by Architecture")
ax1.set_ylabel("Accuracy (%)")
ax1.set_ylim(0, 100)
ax1.tick_params(axis="x", rotation=30)
for b, a in zip(bars1, accs):
    ax1.text(b.get_x() + b.get_width()/2, a + 1, f"{a:.1f}%", ha="center", fontsize=9)

bars2 = ax2.bar(names, times, color="#DD8452")
ax2.set_title("Training Time by Architecture")
ax2.set_ylabel("Seconds")
ax2.tick_params(axis="x", rotation=30)
for b, t in zip(bars2, times):
    ax2.text(b.get_x() + b.get_width()/2, t + 0.1, f"{t:.1f}s", ha="center", fontsize=9)

plt.tight_layout()
plt.savefig("/home/claude/model_comparison.png", dpi=150)
print("\nSaved chart -> model_comparison.png")

# ------------------------------------------------------------------
# 11. TRY YOUR OWN SENTENCE ON EVERY MODEL
# ------------------------------------------------------------------
def predict_all(sentence):
    x_new = vectorizer(np.array([sentence])).numpy()
    print(f"\nSentence: \"{sentence}\"")
    models = [nn_model, rnn_model, lstm_model, bilstm_model, gru_model, transformer_model]
    for r, m in zip(results, models):
        p = m.predict(x_new, verbose=0)[0][0]
        sentiment = "POSITIVE" if p > 0.5 else "NEGATIVE"
        print(f"  {r['name']:<32} -> {sentiment:<9} (score={p:.2f})")

print("\n" + "=" * 70)
print("TRY IT: predicting a tricky negated sentence on all 6 models")
print("=" * 70)
predict_all("the movie was not amazing")
predict_all("the food was really terrible")
