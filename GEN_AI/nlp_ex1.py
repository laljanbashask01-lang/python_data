import nltk
import re

from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

stop_words = set(stopwords.words('english'))

paragraph = '''Generative artificial intelligence has been applied across multiple industries for content creation and automation. In healthcare, generative models are used for drug discovery and the generation of synthetic medical data to train diagnostic systems.[50] In finance, they are used for report drafting, data generation, and customer service automation.[51] Media and entertainment industries use generative systems for tasks such as music composition, script development, and image or video generation.[52] Researchers and policymakers have raised concerns regarding accuracy, misuse, and impacts on academic and professional work'''

sentences = nltk.sent_tokenize(paragraph)
print(sentences)

cleaned_sentences = []

for sentence in sentences:

    sentence = sentence.lower()

    sentence = re.sub(r'\s+', ' ', sentence)
    sentence = re.sub(r'[^a-zA-Z]', ' ', sentence)

    words = word_tokenize(sentence)
    print(words)

    processed_words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    cleaned_sentences.append(" ".join(processed_words))

print("Cleaned Sentences:\n")

for s in cleaned_sentences:
    print(s)
from sklearn.feature_extraction.text import CountVectorizer

cv = CountVectorizer(binary=True,)

X = cv.fit_transform(cleaned_sentences)

print("Vocabulary:")
print(cv.vocabulary_)

print("\nFirst Cleaned Sentence:")
print(cleaned_sentences[0])

print("\nBag of Words Matrix:")
print(X.toarray())

print("\nFeature Names:")
print(cv.get_feature_names_out())
from sklearn.feature_extraction.text import TfidfVectorizer

tv = TfidfVectorizer(ngram_range=(1,1),max_features=10)
X_tv = tv.fit_transform(cleaned_sentences)
print("\nTF-IDF Matrix:")
print(X_tv[0].toarray())
