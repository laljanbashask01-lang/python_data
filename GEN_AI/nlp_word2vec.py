import gensim.downloader as api
from gensim.models import KeyedVectors

# Download and load model
model = api.load("word2vec-google-news-300")

# Similar words
print(model.most_similar("king"))

# Similarity
print(model.similarity("cricket", "football"))

# Analogy
print(
    model.most_similar(
        positive=["king", "woman"],
        negative=["man"],
        topn=1
    )
)