##############################################################
# TRANSFORMER FROM SCRATCH
# Example:
# Input  : "I love AI"
# Output : "J'aime l'IA"
##############################################################

import torch
import torch.nn as nn
import torch.nn.functional as F
import math

torch.manual_seed(0)

##############################################################
# STEP 1 : TOKENIZATION
##############################################################
# Convert words into token ids
# Tiny fixed vocab, just enough for this one sentence pair.
# 0=PAD, 1=SOS, 2=EOS, then real words.

EN_VOCAB = {"<pad>": 0, "<sos>": 1, "<eos>": 2, "I": 3, "love": 4, "AI": 5}
FR_VOCAB = {"<pad>": 0, "<sos>": 1, "<eos>": 2, "J'aime": 3, "l'IA": 4}
FR_ID2WORD = {v: k for k, v in FR_VOCAB.items()}

src_tokens = ["I", "love", "AI"]
tgt_tokens = ["J'aime", "l'IA"]

src_ids = torch.tensor([[EN_VOCAB[w] for w in src_tokens] + [EN_VOCAB["<eos>"]]])       # (1, 4)
tgt_input_ids = torch.tensor([[FR_VOCAB["<sos>"]] + [FR_VOCAB[w] for w in tgt_tokens]])  # (1, 3) -> decoder input (teacher forcing)
tgt_output_ids = torch.tensor([[FR_VOCAB[w] for w in tgt_tokens] + [FR_VOCAB["<eos>"]]]) # (1, 3) -> what decoder should predict

SRC_VOCAB_SIZE = len(EN_VOCAB)
TGT_VOCAB_SIZE = len(FR_VOCAB)
d_model = 32
n_heads = 4
d_ff = 64
num_layers = 2

##############################################################
# STEP 2 : WORD EMBEDDING
##############################################################
# Token IDs -> Dense vectors
src_embedding = nn.Embedding(SRC_VOCAB_SIZE, d_model)
tgt_embedding = nn.Embedding(TGT_VOCAB_SIZE, d_model)

##############################################################
# STEP 3 : POSITIONAL ENCODING
##############################################################
# Add position information because Transformer doesn't know word order
class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=50):
        super().__init__()
        pos = torch.arange(max_len).unsqueeze(1)
        i = torch.arange(d_model).unsqueeze(0)
        angle_rates = 1 / torch.pow(10000, (2 * (i // 2)) / d_model)
        angles = pos * angle_rates
        pe = torch.zeros(max_len, d_model)
        pe[:, 0::2] = torch.sin(angles[:, 0::2])
        pe[:, 1::2] = torch.cos(angles[:, 1::2])
        self.register_buffer("pe", pe.unsqueeze(0))

    def forward(self, x):
        return x + self.pe[:, :x.size(1)]

pos_encoding = PositionalEncoding(d_model)

##############################################################
# ===================== ENCODER ==============================
##############################################################

##############################################################
# STEP 4 : CREATE Q, K, V MATRICES
##############################################################
# Q = XWq , K = XWk , V = XWv
##############################################################
# STEP 5 : SELF ATTENTION
##############################################################
# Attention(Q,K,V) = softmax(QK^T / sqrt(dk)) V
##############################################################
# STEP 6 : MULTI HEAD ATTENTION
##############################################################
# Split into multiple heads -> Head1, Head2, Head3 -> Concatenate -> Linear Layer

class MultiHeadAttention(nn.Module):
    """Handles STEP 4, 5, and 6 together, plus reused later for
    decoder masked self-attention (STEP 14/15) and cross-attention (STEP 18)."""
    def __init__(self, d_model, n_heads):
        super().__init__()
        assert d_model % n_heads == 0
        self.d_k = d_model // n_heads
        self.n_heads = n_heads
        self.W_q = nn.Linear(d_model, d_model)
        self.W_k = nn.Linear(d_model, d_model)
        self.W_v = nn.Linear(d_model, d_model)
        self.W_o = nn.Linear(d_model, d_model)

    def forward(self, query_input, key_input, value_input, mask=None):
        B, Lq, _ = query_input.shape
        Lk = key_input.shape[1]

        Q = self.W_q(query_input).view(B, Lq, self.n_heads, self.d_k).transpose(1, 2)
        K = self.W_k(key_input).view(B, Lk, self.n_heads, self.d_k).transpose(1, 2)
        V = self.W_v(value_input).view(B, Lk, self.n_heads, self.d_k).transpose(1, 2)

        scores = Q @ K.transpose(-2, -1) / math.sqrt(self.d_k)   # STEP 5.1 & 5.2
        if mask is not None:
            scores = scores.masked_fill(mask == 0, float("-inf"))
        weights = torch.softmax(scores, dim=-1)                  # STEP 5.3
        attn_out = weights @ V                                    # STEP 5.4

        attn_out = attn_out.transpose(1, 2).contiguous().view(B, Lq, self.n_heads * self.d_k)
        return self.W_o(attn_out)                                 # concat + linear (STEP 6)

##############################################################
# STEP 9 : FEED FORWARD NEURAL NETWORK
##############################################################
# Linear -> ReLU/GELU -> Linear
class FeedForward(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(d_model, d_ff),
            nn.ReLU(),
            nn.Linear(d_ff, d_model),
        )

    def forward(self, x):
        return self.net(x)

class EncoderLayer(nn.Module):
    """One encoder block = STEP 4-11"""
    def __init__(self, d_model, n_heads, d_ff):
        super().__init__()
        self.self_attn = MultiHeadAttention(d_model, n_heads)     # STEP 4-6
        self.norm1 = nn.LayerNorm(d_model)                        # STEP 7+8
        self.ffn = FeedForward(d_model, d_ff)                     # STEP 9
        self.norm2 = nn.LayerNorm(d_model)                        # STEP 10+11

    def forward(self, x):
        attn_out = self.self_attn(x, x, x)                        # self-attention: Q=K=V=x
        x = self.norm1(x + attn_out)                              # STEP 7: residual, STEP 8: layernorm
        ffn_out = self.ffn(x)                                     # STEP 9
        x = self.norm2(x + ffn_out)                                # STEP 10: residual, STEP 11: layernorm
        return x

class Encoder(nn.Module):
    def __init__(self, num_layers, d_model, n_heads, d_ff):
        super().__init__()
        self.layers = nn.ModuleList([EncoderLayer(d_model, n_heads, d_ff) for _ in range(num_layers)])

    def forward(self, x):
        for layer in self.layers:
            x = layer(x)
        return x  # STEP 11 output: "Final Encoder Output"

##############################################################
# ===================== DECODER ==============================
##############################################################

class DecoderLayer(nn.Module):
    """One decoder block = STEP 14-23"""
    def __init__(self, d_model, n_heads, d_ff):
        super().__init__()
        self.masked_self_attn = MultiHeadAttention(d_model, n_heads)  # STEP 14+15
        self.norm1 = nn.LayerNorm(d_model)                             # STEP 16+17
        self.cross_attn = MultiHeadAttention(d_model, n_heads)         # STEP 18
        self.norm2 = nn.LayerNorm(d_model)                             # STEP 19+20
        self.ffn = FeedForward(d_model, d_ff)                          # STEP 21
        self.norm3 = nn.LayerNorm(d_model)                             # STEP 22+23

    def forward(self, x, encoder_output, causal_mask):
        # STEP 14: Decoder cannot see future words -> causal_mask blocks it
        self_attn_out = self.masked_self_attn(x, x, x, mask=causal_mask)  # STEP 14+15
        x = self.norm1(x + self_attn_out)                                  # STEP 16+17

        # STEP 18: Query -> Decoder, Key/Value -> Encoder
        cross_out = self.cross_attn(x, encoder_output, encoder_output)
        x = self.norm2(x + cross_out)                                     # STEP 19+20

        ffn_out = self.ffn(x)                                             # STEP 21
        x = self.norm3(x + ffn_out)                                       # STEP 22+23
        return x

class Decoder(nn.Module):
    def __init__(self, num_layers, d_model, n_heads, d_ff):
        super().__init__()
        self.layers = nn.ModuleList([DecoderLayer(d_model, n_heads, d_ff) for _ in range(num_layers)])

    def forward(self, x, encoder_output, causal_mask):
        for layer in self.layers:
            x = layer(x, encoder_output, causal_mask)
        return x

def make_causal_mask(seq_len):
    # STEP 14: lower-triangular -> position i can only see positions <= i
    return torch.tril(torch.ones(seq_len, seq_len)).unsqueeze(0).unsqueeze(0)

##############################################################
# Wrap everything: full Transformer (encoder + decoder + output head)
##############################################################
class Transformer(nn.Module):
    def __init__(self):
        super().__init__()
        self.src_embedding = src_embedding
        self.tgt_embedding = tgt_embedding
        self.pos_encoding = pos_encoding
        self.encoder = Encoder(num_layers, d_model, n_heads, d_ff)
        self.decoder = Decoder(num_layers, d_model, n_heads, d_ff)
        ##############################################################
        # STEP 24 : LINEAR LAYER
        ##############################################################
        # Hidden Dimension -> Vocabulary Size
        self.output_linear = nn.Linear(d_model, TGT_VOCAB_SIZE)

    def forward(self, src_ids, tgt_input_ids):
        src_x = self.pos_encoding(self.src_embedding(src_ids))          # STEP 2+3
        enc_out = self.encoder(src_x)                                    # STEP 4-11

        tgt_x = self.pos_encoding(self.tgt_embedding(tgt_input_ids))     # STEP 12+13
        causal_mask = make_causal_mask(tgt_input_ids.size(1))
        dec_out = self.decoder(tgt_x, enc_out, causal_mask)               # STEP 14-23

        logits = self.output_linear(dec_out)                             # STEP 24
        return logits

##############################################################
# STEP 25 : SOFTMAX  (done inside CrossEntropyLoss during training,
#                      done explicitly during inference below)
##############################################################
# STEP 26 : NEXT WORD PREDICTION -> highest probability word (argmax)
##############################################################
# STEP 27 : CROSS ENTROPY LOSS
##############################################################
# STEP 28 : BACKPROPAGATION
##############################################################
# STEP 29 : UPDATE WEIGHTS (Adam Optimizer)
##############################################################
# STEP 30 : REPEAT UNTIL TRAINING COMPLETES
##############################################################

model = Transformer()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)   # STEP 29
loss_fn = nn.CrossEntropyLoss()                              # STEP 27

print("Training toy transformer to translate: 'I love AI' -> \"J'aime l'IA\"\n")
for epoch in range(300):                                      # STEP 30: repeat
    optimizer.zero_grad()
    logits = model(src_ids, tgt_input_ids)                    # forward pass (STEP 2-24)
    loss = loss_fn(logits.view(-1, TGT_VOCAB_SIZE), tgt_output_ids.view(-1))  # STEP 27
    loss.backward()                                            # STEP 28
    optimizer.step()                                           # STEP 29

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch+1:>3} | loss: {loss.item():.4f}")

##############################################################
# INFERENCE: greedy decode, one token at a time
##############################################################
print("\n--- Inference (greedy decoding) ---")
model.eval()
with torch.no_grad():
    src_x = model.pos_encoding(model.src_embedding(src_ids))
    enc_out = model.encoder(src_x)

    decoder_input = torch.tensor([[FR_VOCAB["<sos>"]]])  # start with <sos>
    predicted_words = []

    for _ in range(len(tgt_tokens) + 1):  # +1 to allow <eos>
        tgt_x = model.pos_encoding(model.tgt_embedding(decoder_input))
        causal_mask = make_causal_mask(decoder_input.size(1))
        dec_out = model.decoder(tgt_x, enc_out, causal_mask)
        logits = model.output_linear(dec_out)

        next_token_logits = logits[0, -1]                # last position's prediction
        probs = F.softmax(next_token_logits, dim=-1)      # STEP 25
        next_id = torch.argmax(probs).item()              # STEP 26

        if next_id == FR_VOCAB["<eos>"]:
            break
        predicted_words.append(FR_ID2WORD[next_id])
        decoder_input = torch.cat([decoder_input, torch.tensor([[next_id]])], dim=1)

print(f"Input     : {' '.join(src_tokens)}")
print(f"Predicted : {' '.join(predicted_words)}")
print(f"Expected  : {' '.join(tgt_tokens)}")