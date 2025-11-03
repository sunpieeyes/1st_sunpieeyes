import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OrdinalEncoder, LabelEncoder
from sklearn.naive_bayes import CategoricalNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = pd.read_csv("dataset_diseases.csv")

X = data[["Test", "Age_Group"]]   
y = data["Status"]                

encoder_X = OrdinalEncoder()
X_encoded = encoder_X.fit_transform(X)

encoder_y = LabelEncoder()
y_encoded = encoder_y.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y_encoded, test_size=0.3, random_state=42
)

model = CategoricalNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Точность модели (accuracy):", round(accuracy, 2))
print()

print("Отчёт по классификации:")
print(classification_report(y_test, y_pred, target_names=encoder_y.classes_))
print("Матрица ошибок:")
print(confusion_matrix(y_test, y_pred))

