import pandas as pd
import numpy as np
import nltk
import re
from tqdm import tqdm

# NLTK Downloads
nltk.download('stopwords')
nltk.download('wordnet')

# Load Dataset
messages = pd.read_csv("SMSSpamCollection.txt", sep="\t", header=None)
messages.columns = ["label", "message"]

# Imports
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

# Text Cleaning
corpus = []

for i in range(len(messages)):
    review = re.sub('[^a-zA-Z]', ' ', messages['message'][i])
    review = review.lower()
    review = review.split()

    review = [
        lemmatizer.lemmatize(word)
        for word in review
        if word not in stopwords.words('english')
    ]

    review = ' '.join(review)
    corpus.append(review)

print("First Cleaned Message:")
print(corpus[0])

# Convert Labels
Y = pd.get_dummies(messages['label'])
Y = Y.iloc[:, 1].values

print("Label Shape:", Y.shape)

# Load Pretrained Google News Word2Vec
import gensim.downloader as api

print("Loading Google News Word2Vec Model...")
wv = api.load("word2vec-google-news-300")

print("Model Loaded Successfully!")

# Example Vector
print("King Vector Shape:")
print(wv['king'].shape)

# Tokenize Corpus
sentences = [sentence.split() for sentence in corpus]

# Average Word2Vec Function
def avg_word2vec(doc):
    vectors = []

    for word in doc:
        if word in wv:
            vectors.append(wv[word])

    if len(vectors) == 0:
        return np.zeros(300)

    return np.mean(vectors, axis=0)

# Create Feature Matrix
X = []

for sentence in tqdm(sentences):
    X.append(avg_word2vec(sentence))

X = np.array(X)

print("Feature Matrix Shape:")
print(X.shape)

# Train Test Split
from sklearn.model_selection import train_test_split

X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.20,
    random_state=0
)

print("Training Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)

# Random Forest Model
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=0
)

model.fit(X_train, Y_train)

# Prediction
Y_pred = model.predict(X_test)

# Evaluation
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("\nAccuracy:")
print(accuracy_score(Y_test, Y_pred))

print("\nClassification Report:")
print(classification_report(Y_test, Y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(Y_test, Y_pred))