import math
import torch
import torch.nn as nn
import torch.nn.functional as F


# ============================================================
# 1. POSITIONAL ENCODING
# ============================================================

class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=100):
        super().__init__()

        pe = torch.zeros(max_len, d_model)

        position = torch.arange(0, max_len).unsqueeze(1).float()

        div_term = torch.exp(
            torch.arange(0, d_model, 2).float()
            * (-math.log(10000.0) / d_model)
        )

        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)

        # [1, max_len, d_model]
        pe = pe.unsqueeze(0)

        self.register_buffer("pe", pe)

    def forward(self, x):
        return x + self.pe[:, :x.size(1)]


# ============================================================
# 2. SINGLE-HEAD SCALED DOT-PRODUCT ATTENTION
# ============================================================

class SingleHeadAttention(nn.Module):
    def __init__(self, d_model):
        super().__init__()

        self.d_model = d_model

        self.W_q = nn.Linear(d_model, d_model)
        self.W_k = nn.Linear(d_model, d_model)
        self.W_v = nn.Linear(d_model, d_model)

    def forward(self, query, key, value, mask=None):

        # Create Q, K, V
        Q = self.W_q(query)
        K = self.W_k(key)
        V = self.W_v(value)

        # QK^T / sqrt(d_k)
        scores = torch.matmul(
            Q,
            K.transpose(-2, -1)
        ) / math.sqrt(self.d_model)

        # Apply mask if required
        if mask is not None:
            scores = scores.masked_fill(mask == 0, float("-inf"))

        # Softmax
        attention_weights = F.softmax(scores, dim=-1)

        # Attention × V
        output = torch.matmul(attention_weights, V)

        return output


# ============================================================
# 3. FEED FORWARD NETWORK
# ============================================================

class FeedForward(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()

        self.linear1 = nn.Linear(d_model, d_ff)
        self.linear2 = nn.Linear(d_ff, d_model)

    def forward(self, x):
        return self.linear2(
            F.relu(self.linear1(x))
        )


# ============================================================
# 4. ENCODER LAYER
# ============================================================

class EncoderLayer(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()

        self.attention = SingleHeadAttention(d_model)
        self.feed_forward = FeedForward(d_model, d_ff)

        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)

    def forward(self, x):

        # Self Attention
        attention_output = self.attention(
            query=x,
            key=x,
            value=x
        )

        # Residual + LayerNorm
        x = self.norm1(x + attention_output)

        # Feed Forward
        ff_output = self.feed_forward(x)

        # Residual + LayerNorm
        x = self.norm2(x + ff_output)

        return x


# ============================================================
# 5. DECODER LAYER
# ============================================================

class DecoderLayer(nn.Module):
    def __init__(self, d_model, d_ff):
        super().__init__()

        # Masked self-attention
        self.self_attention = SingleHeadAttention(d_model)

        # Encoder-Decoder / Cross Attention
        self.cross_attention = SingleHeadAttention(d_model)

        self.feed_forward = FeedForward(d_model, d_ff)

        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.norm3 = nn.LayerNorm(d_model)

    def forward(self, x, encoder_output, target_mask):

        # ----------------------------------
        # Masked Self Attention
        # ----------------------------------

        self_attention_output = self.self_attention(
            query=x,
            key=x,
            value=x,
            mask=target_mask
        )

        x = self.norm1(
            x + self_attention_output
        )

        # ----------------------------------
        # Cross Attention
        # ----------------------------------

        cross_attention_output = self.cross_attention(
            query=x,
            key=encoder_output,
            value=encoder_output
        )

        x = self.norm2(
            x + cross_attention_output
        )

        # ----------------------------------
        # Feed Forward
        # ----------------------------------

        ff_output = self.feed_forward(x)

        x = self.norm3(
            x + ff_output
        )

        return x


# ============================================================
# 6. COMPLETE SINGLE-HEAD TRANSFORMER
# ============================================================

class SingleHeadTransformer(nn.Module):
    def __init__(
        self,
        src_vocab_size,
        tgt_vocab_size,
        d_model=64,
        d_ff=128,
        num_layers=2
    ):
        super().__init__()

        self.d_model = d_model

        self.src_embedding = nn.Embedding(
            src_vocab_size,
            d_model
        )

        self.tgt_embedding = nn.Embedding(
            tgt_vocab_size,
            d_model
        )

        self.position = PositionalEncoding(d_model)

        self.encoder_layers = nn.ModuleList([
            EncoderLayer(d_model, d_ff)
            for _ in range(num_layers)
        ])

        self.decoder_layers = nn.ModuleList([
            DecoderLayer(d_model, d_ff)
            for _ in range(num_layers)
        ])

        self.output_layer = nn.Linear(
            d_model,
            tgt_vocab_size
        )

    def create_target_mask(self, target):

        seq_len = target.size(1)

        # Lower triangular matrix
        mask = torch.tril(
            torch.ones(seq_len, seq_len)
        )

        return mask.to(target.device)

    def encode(self, src):

        x = self.src_embedding(src)

        x = x * math.sqrt(self.d_model)

        x = self.position(x)

        for layer in self.encoder_layers:
            x = layer(x)

        return x

    def decode(self, target, encoder_output):

        x = self.tgt_embedding(target)

        x = x * math.sqrt(self.d_model)

        x = self.position(x)

        target_mask = self.create_target_mask(target)

        for layer in self.decoder_layers:
            x = layer(
                x,
                encoder_output,
                target_mask
            )

        return x

    def forward(self, src, target):

        encoder_output = self.encode(src)

        decoder_output = self.decode(
            target,
            encoder_output
        )

        logits = self.output_layer(
            decoder_output
        )

        return logits


# ============================================================
# 7. TEST
# ============================================================

src_vocab_size = 1000
tgt_vocab_size = 1200

model = SingleHeadTransformer(
    src_vocab_size=src_vocab_size,
    tgt_vocab_size=tgt_vocab_size,
    d_model=64,
    d_ff=128,
    num_layers=2
)

# batch_size = 2
# source sequence length = 5

src = torch.tensor([
    [10, 20, 30, 40, 50],
    [15, 25, 35, 45, 55]
])

# target sequence length = 4

target = torch.tensor([
    [1, 100, 200, 300],
    [1, 150, 250, 350]
])

output = model(src, target)

print("Source shape:", src.shape)
print("Target shape:", target.shape)
print("Output shape:", output.shape)