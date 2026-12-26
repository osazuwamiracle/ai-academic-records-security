import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix

np.random.seed(42)
n = 2000

# Synthetic academic records
data = pd.DataFrame({
    "login_hour": np.random.normal(13, 3, n).clip(0, 23),
    "failed_logins": np.random.poisson(1, n),
    "grade_changes": np.random.poisson(0.5, n),
    "record_access": np.random.poisson(20, n),
    "ip_changes": np.random.poisson(0.3, n),
    "session_minutes": np.random.normal(45, 15, n).clip(5, 180),
})
y = np.zeros(n, dtype=int)

# Inject 5% anomalies (unauthorised access patterns)
idx = np.random.choice(n, 100, replace=False)
y[idx] = 1
data.loc[idx, "login_hour"] = np.random.normal(10, 5, 100).clip(0, 23)
data.loc[idx, "failed_logins"] += np.random.randint(2, 7, 100)
data.loc[idx, "grade_changes"] += np.random.randint(1, 5, 100)
data.loc[idx, "record_access"] += np.random.randint(10, 45, 100)
data.loc[idx, "ip_changes"] += np.random.randint(1, 4, 100)

X_train, X_test, y_train, y_test = train_test_split(
    data, y, test_size=0.3, random_state=42, stratify=y
)

results = []

# Model 1: Isolation Forest (unsupervised)
iso = IsolationForest(contamination=0.05, random_state=42)
iso.fit(X_train)
pred_iso = (iso.predict(X_test) == -1).astype(int)
score_iso = -iso.decision_function(X_test)
results.append(["Isolation Forest", accuracy_score(y_test, pred_iso),
                precision_score(y_test, pred_iso), recall_score(y_test, pred_iso),
                f1_score(y_test, pred_iso), roc_auc_score(y_test, score_iso)])

# Model 2: Random Forest (supervised)
rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)
pred_rf = rf.predict(X_test)
score_rf = rf.predict_proba(X_test)[:, 1]
results.append(["Random Forest", accuracy_score(y_test, pred_rf),
                precision_score(y_test, pred_rf), recall_score(y_test, pred_rf),
                f1_score(y_test, pred_rf), roc_auc_score(y_test, score_rf)])

cols = ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"]
df = pd.DataFrame(results, columns=cols)
print(df.round(4).to_string(index=False))
print("\nIsolation Forest confusion matrix:\n", confusion_matrix(y_test, pred_iso))
print("\nRandom Forest confusion matrix:\n", confusion_matrix(y_test, pred_rf))

df.to_csv("results.csv", index=False)

df.set_index("Model")[cols[1:]].plot(kind="bar", figsize=(9, 5))
plt.ylim(0, 1.05)
plt.ylabel("Score")
plt.title("Anomaly Detection Performance: Academic Records Security")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("figure1_performance.png", dpi=300)
plt.show()
print("\nSaved: results.csv and figure1_performance.png")
