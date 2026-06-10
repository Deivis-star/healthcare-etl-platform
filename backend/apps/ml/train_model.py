
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("../../datasets/dataset_clean.csv")

features = [
    "edad",
    "IMC",
    "glucosa",
    "colesterol",
    "presión_sistólica",
    "frecuencia_cardiaca"
]

df = df.dropna()

encoder = LabelEncoder()
df["riesgo_enfermedad"] = encoder.fit_transform(df["riesgo_enfermedad"])

X = df[features]
y = df["riesgo_enfermedad"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

joblib.dump(model, "risk_model.pkl")
print("Modelo guardado")
