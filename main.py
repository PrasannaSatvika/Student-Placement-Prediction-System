import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("test.csv")

# Encoding
df["Gender"] = df["Gender"].map({
    "Male": 0,
    "Female": 1
})

df["Placement_Status"] = df["Placement_Status"].map({
    "Placed": 1,
    "Not Placed": 0
})

df["Degree"] = df["Degree"].astype("category").cat.codes
df["Branch"] = df["Branch"].astype("category").cat.codes

# Features and Target
X = df.drop(["Student_ID", "Placement_Status"], axis=1)
y = df["Placement_Status"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

# Feature Importance
feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance:")
print(feature_importance)
cgpa = float(input("Enter CGPA: "))
projects = int(input("Enter Projects: "))

new_student = pd.DataFrame([{
    "Age": 21,
    "Gender": 1,
    "Degree": 1,
    "Branch": 4,
    "CGPA": cgpa,
    "Internships": 2,
    "Projects": projects,
    "Coding_Skills": 8,
    "Communication_Skills": 9,
    "Aptitude_Test_Score": 85,
    "Soft_Skills_Rating": 8,
    "Certifications": 2,
    "Backlogs": 0
}])

prediction = model.predict(new_student)
if prediction[0] == 1:
    print("Prediction: Placed")
else:
    print("Prediction: Not Placed")