import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib  # For saving the model

# Step 1: Generate Synthetic Dataset (mimicking real health data)
np.random.seed(42)
n_samples = 1000
data = {
    'temperature': np.random.normal(25, 5, n_samples),  # Avg temp in °C
    'humidity': np.random.uniform(30, 90, n_samples),   # Humidity %
    'population_density': np.random.uniform(50, 5000, n_samples),  # People per km²
    'vaccination_rate': np.random.uniform(0, 100, n_samples),     # Vaccination %
    'historical_cases': np.random.poisson(10, n_samples)          # Past cases
}
df = pd.DataFrame(data)
# Target: Outbreak (1 if conditions favor outbreak, else 0)
df['outbreak'] = ((df['temperature'] > 20) & (df['humidity'] > 60) & (df['population_density'] > 1000) & (df['vaccination_rate'] < 50)).astype(int)

# Step 2: Preprocess Data
X = df[['temperature', 'humidity', 'population_density', 'vaccination_rate', 'historical_cases']]
y = df['outbreak']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 3: Train Model (Random Forest Classifier)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 4: Evaluate Model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.2f}")
print("Classification Report:\n", classification_report(y_test, y_pred))

# Step 5: Save Model for Deployment
joblib.dump(model, 'outbreak_model.pkl')
print("Model saved as 'outbreak_model.pkl'")