
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load dataset
df = pd.read_csv("dataset/Crop_recommendation.csv")

# 2. Separate input features and target
X = df.drop("label", axis=1)
y = df["label"].str.lower().str.strip()

# 3. Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 4. Apply MinMaxScaler
mx = MinMaxScaler()
X_train_mx = mx.fit_transform(X_train)
X_test_mx = mx.transform(X_test)

# 5. Apply StandardScaler
sc = StandardScaler()
X_train_sc = sc.fit_transform(X_train_mx)
X_test_sc = sc.transform(X_test_mx)

# 6. Train Random Forest model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train_sc, y_train)

# 7. Check model accuracy
predictions = model.predict(X_test_sc)
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy * 100, 2), "%")

# 8. Save model and scalers
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("minmaxscaler.pkl", "wb") as f:
    pickle.dump(mx, f)

with open("standscaler.pkl", "wb") as f:
    pickle.dump(sc, f)

print("Model saved successfully!")
print("Both scalers saved successfully!")
