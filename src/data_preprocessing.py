import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

TARGET_COL = "left"

def load_hr_data(path:str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    return df

def encode_and_split(df: pd.DataFrame, test_size=0.2, random_state=123):
    y = df[TARGET_COL].astype(int)
    X = df.drop(columns=[TARGET_COL])
    cat = X.select_dtypes(include=['object']).columns.tolist()
    num = [c for c in X.columns if c not in cat]
    X_cat = pd.get_dummies(X[cat], drop_first=True)
    X_all = pd.concat([X[num].reset_index(drop=True), X_cat.reset_index(drop=True)], axis=1)
    X_train, X_test, y_train, y_test = train_test_split(
        X_all, y, test_size=test_size, stratify=y, random_state=random_state
    )
    scaler = StandardScaler(with_mean=False)
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)
    return X_train, X_test, y_train, y_test, X_train_s, X_test_s, scaler
