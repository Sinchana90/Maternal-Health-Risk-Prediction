import pickle
import pandas as pd
import sys 
sys.stdout.flush()
import warnings
warnings.filterwarnings("ignore")

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn import metrics

# ─────────────────────────────────────────────────────
# 1. LOAD DATA
# ─────────────────────────────────────────────────────
print("=" * 50)
print("  MATERNAL HEALTH RISK  ")
print("=" * 50)

dataframe = pd.read_csv("CODE/data/dataset.csv")

print(f"\nShape   : {dataframe.shape}")
print(f"Columns : {list(dataframe.columns)}")
print(f"\nSample (first 5 rows):\n{dataframe.head()}")

# ─────────────────────────────────────────────────────
# 2. MISSING VALUE CHECK
# ─────────────────────────────────────────────────────
print("\n" + "-" * 50)
print("  Missing Values")
print("-" * 50)
print(dataframe.isnull().sum())

if dataframe.isnull().sum().any():
    print("\n[!] Missing values found — filling with column median")
    dataframe[dataframe.columns[:-1]] = dataframe[dataframe.columns[:-1]].fillna(
        dataframe[dataframe.columns[:-1]].median()
    )
    print("[OK] Missing values handled")
else:
    print("\n[OK] No missing values")

# ─────────────────────────────────────────────────────
# 3. LABEL ENCODING
# ─────────────────────────────────────────────────────
print("\n" + "-" * 50)
print("  Label Encoding")
print("-" * 50)

label_encoder = LabelEncoder()

print("Before:", list(dataframe['RiskLevel'].head(5)))
dataframe['RiskLevel'] = label_encoder.fit_transform(dataframe['RiskLevel'])
print("After :", list(dataframe['RiskLevel'].head(5)))

print("\nEncoding map (must match app.py risk_map):")
for i, cls in enumerate(label_encoder.classes_):
    print(f"  {i} = {cls}")

# ─────────────────────────────────────────────────────
# 4. TRAIN / TEST SPLIT
# ─────────────────────────────────────────────────────
X = dataframe.drop('RiskLevel', axis=1)
y = dataframe['RiskLevel']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=0, stratify=y
)

print("\n" + "-" * 50)
print("  Data Split  (stratified, 70/30)")
print("-" * 50)
print(f"Total samples : {dataframe.shape[0]}")
print(f"Train samples : {X_train.shape[0]}")
print(f"Test  samples : {X_test.shape[0]}")

# ─────────────────────────────────────────────────────
# 5. RANDOM FOREST
# ─────────────────────────────────────────────────────
print("\n" + "=" * 50)
print("  Classification — Random Forest")
print("=" * 50)

rf = RandomForestClassifier(class_weight='balanced', random_state=0)
rf.fit(X_train, y_train)
pred_rf = rf.predict(X_test)

acc_rf = metrics.accuracy_score(y_test, pred_rf) * 100

print(f"\n1) Accuracy  = {round(acc_rf, 2)} %")
print(f"2) Error Rate= {round(100 - acc_rf, 2)} %")
print()
print("3) Classification Report")
print(metrics.classification_report(y_test, pred_rf, target_names=label_encoder.classes_))

print("4) Confusion Matrix")
cm = metrics.confusion_matrix(y_test, pred_rf)
cm_df = pd.DataFrame(
    cm,
    index=[f"True:{c}" for c in label_encoder.classes_],
    columns=[f"Pred:{c}" for c in label_encoder.classes_]
)
print(cm_df)

print("\n5) Cross Validation (5-fold)")
cv_rf = cross_val_score(
    RandomForestClassifier(class_weight='balanced', random_state=0),
    X, y, cv=5
)
print(f"   Fold Scores   : {[round(s * 100, 2) for s in cv_rf]}")
print(f"   Mean Accuracy : {round(cv_rf.mean() * 100, 2)} %")
print(f"   Std Deviation : {round(cv_rf.std() * 100, 2)} %")

print("\n6) Feature Importances")
fi = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
for feat, score in fi.items():
    bar = "█" * int(score * 40)
    print(f"   {feat:<14} {score:.4f}  {bar}")

# ─────────────────────────────────────────────────────
# 6. DECISION TREE
# ─────────────────────────────────────────────────────
print("\n" + "=" * 50)
print("  Classification — Decision Tree")
print("=" * 50)

dt = DecisionTreeClassifier(class_weight='balanced', random_state=0)
dt.fit(X_train, y_train)
pred_dt = dt.predict(X_test)

acc_dt = metrics.accuracy_score(y_test, pred_dt) * 100

print(f"\n1) Accuracy  = {round(acc_dt, 2)} %")
print(f"2) Error Rate= {round(100 - acc_dt, 2)} %")
print()
print("3) Classification Report")
print(metrics.classification_report(y_test, pred_dt, target_names=label_encoder.classes_))

print("4) Cross Validation (5-fold)")
cv_dt = cross_val_score(
    DecisionTreeClassifier(class_weight='balanced', random_state=0),
    X, y, cv=5
)
print(f"   Mean Accuracy : {round(cv_dt.mean() * 100, 2)} %")
print(f"   Std Deviation : {round(cv_dt.std() * 100, 2)} %")

# ─────────────────────────────────────────────────────
# 7. COMPARISON SUMMARY
# ─────────────────────────────────────────────────────
print("\n" + "=" * 50)
print("  Model Comparison")
print("=" * 50)
print(f"  {'Model':<20} {'Test Acc':>10}  {'CV Mean':>10}")
print("  " + "-" * 44)
print(f"  {'Random Forest':<20} {acc_rf:>9.2f}%  {cv_rf.mean()*100:>9.2f}%")
print(f"  {'Decision Tree':<20} {acc_dt:>9.2f}%  {cv_dt.mean()*100:>9.2f}%")
print(f"\n  Random Forest is saved as the production model.")

# ─────────────────────────────────────────────────────
# 8. SAVE MODEL
# ─────────────────────────────────────────────────────
with open('CODE/data/model.pickle', 'wb') as f:
    pickle.dump((rf, label_encoder), f)

print("\n[OK] Model saved to CODE/data/model.pickle")
print("\nDone.")
