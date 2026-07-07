import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("personality_text_dataset.csv")

X = df["text"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train vectorizer
vectorizer = TfidfVectorizer(stop_words='english')
X_train_tfidf = vectorizer.fit_transform(X_train)

# Train model
model = LogisticRegression(max_iter=200)
model.fit(X_train_tfidf, y_train)

# Save vectorizer
with open("utils/text_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

# Save model
with open("utils/text_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✔ text_vectorizer.pkl and text_model.pkl created successfully!")
