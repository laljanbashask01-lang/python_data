import tensorflow as tf
import numpy as np
import pandas as pd
import nltk
import re
from nltk.stem.porter import PorterStemmer
from nltk.corpus import stopwords
from tensorflow.keras.layers import Embedding
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import one_hot
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from sklearn.metrics import accuracy_score

nltk.download('stopwords')

# ---------------- 1. Load & clean ----------------
df = pd.read_csv('fake_news.csv')          # <-- fixed filename
print("Nulls before dropna:\n", df.isnull().sum())

df = df.dropna()
df = df.reset_index(drop=True)         # important after dropna - keeps indices 0..N-1
print("\nNulls after dropna:\n", df.isnull().sum())

X = df.drop('label', axis=1)
Y = df['label']
print("\nX shape:", X.shape, "| Y shape:", Y.shape)

voc_size = 5000   # bumped up from 500 - too small a vocab loses too much signal

mes = X.copy()
print("\nSample title:", mes['title'][1])

# ---------------- 2. Text preprocessing ----------------
ps = PorterStemmer()
stop_words = set(stopwords.words('english'))   # compute ONCE, not inside the loop

corpus = []
for i in range(len(mes)):
    rev = re.sub('[^a-zA-Z]', ' ', mes['title'][i])   # fixed: proper 3-arg re.sub
    rev = rev.lower()
    rev = rev.split()
    rev = [ps.stem(word) for word in rev if word not in stop_words]  # fixed: loop over rev, not mes
    rev = ' '.join(rev)                                # fixed: join with space
    corpus.append(rev)

print("\nSample cleaned text:", corpus[1])

# ---------------- 3. One-hot representation ----------------
onehot_repr = [one_hot(words, voc_size) for words in corpus]

# ---------------- 4. Padding ----------------
sent_length = 20   # max words per title - adjust based on your title length distribution
embedded_docs = pad_sequences(onehot_repr, padding='pre', maxlen=sent_length)
print("\nPadded shape:", embedded_docs.shape)

# ---------------- 5. Build LSTM model ----------------
embedding_vector_features = 40

model = Sequential()
model.add(Embedding(voc_size, embedding_vector_features))
model.add(Dropout(0.3))
model.add(LSTM(100))
model.add(Dropout(0.3))
model.add(Dense(1, activation='sigmoid'))

model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
print(model.summary())

# ---------------- 6. Train/test split ----------------
X_final = np.array(embedded_docs)
y_final = np.array(Y)

X_train, X_test, y_train, y_test = train_test_split(
    X_final, y_final, test_size=0.33, random_state=42
)

# ---------------- 7. Train ----------------
model.fit(
    X_train, y_train,
    validation_data=(X_test, y_test),
    epochs=10,
    batch_size=64
)

# ---------------- 8. Evaluate ----------------
y_pred_prob = model.predict(X_test)
y_pred = (y_pred_prob > 0.5).astype(int)

print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nAccuracy Score:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))