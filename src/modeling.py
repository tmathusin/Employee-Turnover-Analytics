import numpy as np
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import roc_auc_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

def get_models(random_state=123):
    return {
        "Logistic Regression": LogisticRegression(max_iter=200),
        "Random Forest": RandomForestClassifier(n_estimators=300, random_state=random_state),
        "Gradient Boosting": GradientBoostingClassifier(random_state=random_state),
    }

def cv_scores(model, X, y, cv=5):
    scoring = ["accuracy", "precision", "recall", "f1", "roc_auc"]
    skf = StratifiedKFold(n_splits=cv, shuffle=True, random_state=123)
    res = cross_validate(model, X, y, scoring=scoring, cv=skf, return_train_score=False)
    return {k: float(np.mean(v)) for k, v in res.items() if k.startswith("test_")}

def final_fit_and_reports(model, X_train, y_train, X_test, y_test):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_proba = getattr(model, "predict_proba", None)
    proba = y_proba(X_test)[:,1] if y_proba is not None else None
    metrics = {
        "roc_auc": roc_auc_score(y_test, proba) if proba is not None else np.nan,
        "report": classification_report(y_test, y_pred, output_dict=False),
        "cm": confusion_matrix(y_test, y_pred).tolist(),
        "y_pred": y_pred.tolist(),
        "y_proba": proba.tolist() if proba is not None else None
    }
    return metrics
