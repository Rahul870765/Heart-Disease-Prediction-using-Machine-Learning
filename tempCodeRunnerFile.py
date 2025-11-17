import os

files = ['tree.pkl', 'LogisticRegression.pkl', 'RandomForest.pkl', 'SVM.pkl', 'gridrf.pkl']

for f in files:
    if os.path.exists(f):
        print(f"{f} → {os.path.getsize(f)} bytes")
    else:
        print(f"{f} → ❌ File not found")
