import pickle

modelnames = [
    'tree.pkl',
    'LogisticRegression.pkl',
    'RandomForest.pkl',
    'SVM.pkl',
    'gridrf.pkl'
]

for name in modelnames:
    try:
        with open(name, 'rb') as f:
            model = pickle.load(f)
        print(f"✅ {name} loaded successfully")
    except Exception as e:
        print(f"❌ {name} failed to load: {e}")
