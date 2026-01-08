import pandas as pd
import re
from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("dataset.csv")

# Function to extract URL-only features
def extract_url_features(url):
    return {
        'URLLength': len(url),
        'IsDomainIP': 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        'IsHTTPS': 1 if url.startswith("https") else 0,
        'HasHyphen': url.count('-'),
        'HasAt': url.count('@'),
        'HasDot': url.count('.'),
        'HasSlash': url.count('/'),
        'Bank': 1 if 'bank' in url.lower() else 0,
        'Pay': 1 if 'pay' in url.lower() else 0,
        'Crypto': 1 if 'crypto' in url.lower() else 0,
    }

# Extract features
feature_rows = []
for url in df['URL']:
    feature_rows.append(extract_url_features(str(url)))

X = pd.DataFrame(feature_rows)
y = df['label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Save model
joblib.dump(model, "url_phishing_model.pkl")
print("URL-based model saved")
